"""Explicit, bounded execution of the shipped trusted ngspice-47 netlists."""
import argparse
import json
import math
import os
import re
import shutil
import subprocess
from pathlib import Path
from uuid import uuid4
from circuit_core import Circuit, Part, first_order, rc_transfer, second_order

ROOT = Path(__file__).resolve().parent


def dc_circuit(name):
    cases = {
        'divider': [Part('V1','in','0',12),Part('R1','in','out',1000),Part('R2','out','0',2000)],
        'supernode': [Part('V1','a','b',2),Part('I1','0','a',.001),Part('R1','a','0',1000),Part('R2','b','0',1000)],
        'vcvs': [Part('V1','in','0',1),Part('E1','out','0',3,'in','0'),Part('R1','out','0',1000)],
        'vccs': [Part('V1','in','0',1),Part('G1','out','0',.002,'in','0'),Part('R1','out','0',1000)],
        'cccs': [Part('V1','in','0',1),Part('R1','in','sense',1000),Part('Vsen','sense','0',0),Part('F1','out','0',2,control='Vsen'),Part('R2','out','0',1000)],
        'ccvs': [Part('V1','in','0',1),Part('R1','in','sense',1000),Part('Vsen','sense','0',0),Part('H1','out','0',1000,control='Vsen'),Part('R2','out','0',1000)],
        'dc_inductor': [Part('V1','in','0',1),Part('R1','in','out',100),Part('L1','out','0',.1)],
    }
    return Circuit(cases[name])


def parse_table(path):
    raw = path.read_bytes()
    if len(raw) > 2_000_000:
        raise ValueError('SPICE output exceeds teaching budget')
    rows = []
    for line in raw.decode('ascii').splitlines():
        if not line.strip() or not re.match(r'^\s*[+-]?(?:\d|\.)', line):
            continue
        row = [float(x) for x in line.split()]
        if not all(math.isfinite(x) for x in row):
            raise ValueError('nonfinite SPICE result')
        rows.append(row)
    if not rows:
        raise ValueError('no numeric SPICE results')
    return rows


def verify(executable):
    executable = str(Path(executable).resolve(strict=True))
    version = subprocess.run([executable,'--version'],capture_output=True,text=True,timeout=10,check=True)
    if not re.search(r'ngspice-47\b', version.stdout + version.stderr):
        raise ValueError('this verification baseline requires ngspice 47')
    cases = json.loads((ROOT/'netlists/cases.json').read_text(encoding='utf-8'))
    runtime = ROOT/'.runtime';scratch = runtime/uuid4().hex;scratch.mkdir(parents=True)
    reports = []
    try:
        for case in cases:
            name = case['name']
            if not re.fullmatch(r'[a-z_]+',name):
                raise ValueError('invalid fixture name')
            folder = scratch/name;folder.mkdir()
            shutil.copyfile(ROOT/'netlists'/f'{name}.cir',folder/'circuit.cir')
            # -n disables user .spiceinit; only the bundled reviewed netlists run.
            result = subprocess.run([executable,'-n','-b','circuit.cir'],cwd=folder,capture_output=True,text=True,timeout=20)
            if result.returncode != 0:
                raise RuntimeError(f'{name}: ngspice failed: '+(result.stdout+result.stderr)[-1500:])
            rows = parse_table(folder/'result.dat')
            if case['mode'] == 'dc':
                actual = rows[-1][1:]
                if len(actual) != len(case['expected']):
                    raise ValueError(f'{name}: unexpected output columns')
                error = max(abs(a-b) for a,b in zip(actual,case['expected']))
                if any(not math.isclose(a,b,rel_tol=2e-6,abs_tol=1e-9) for a,b in zip(actual,case['expected'])):
                    raise AssertionError((name,actual,case['expected']))
                if name != 'spice_suffix':
                    solved = dc_circuit(name).solve()
                    mna_values=[solved['voltages' if expr.startswith('v(') else 'currents'][expr[2:-1]] for expr in case['outputs']]
                    if any(abs(a-b)>1e-8*max(1,abs(b)) for a,b in zip(mna_values,case['expected'])):
                        raise AssertionError((name,'MNA values differ',mna_values))
                    if abs(solved['power_sum']) > 1e-8 or solved['relative_residual'] > 1e-9:
                        raise AssertionError('MNA consistency failure')
            elif case['mode'] == 'ac':
                error = max(abs(complex(row[1],row[2])-rc_transfer(row[0],1000,1e-6)) for row in rows)
                if error > 2e-7:
                    raise AssertionError((name,error))
            else:
                if name == 'rc_step':
                    expected = lambda t:first_order(t,0,1,.001)
                elif name == 'rl_step':
                    expected = lambda t:first_order(t,0,.01,.001)
                else:
                    alpha = {'rlc_under':200,'rlc_critical':1000,'rlc_over':2000}[name]
                    expected = lambda t:second_order(t,0,0,1,alpha,1000)['value']
                error = max(abs(row[1]-expected(row[0])) for row in rows)
                tolerance = 3e-6 if name == 'rl_step' else 3e-4
                if error > tolerance:
                    raise AssertionError((name,error,tolerance))
            reports.append({'case':name,'mode':case['mode'],'rows':len(rows),'max_absolute_error':error})
        return {'baseline':'ngspice 47','cases':reports,'result':'PASS','scope':'ideal linear circuits; no hardware measurements'}
    finally:
        assert scratch.resolve().is_relative_to(runtime.resolve())
        shutil.rmtree(scratch)


if __name__ == '__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--ngspice',default=os.environ.get('NGSPICE'));parser.add_argument('--report',type=Path);args=parser.parse_args()
    if not args.ngspice:parser.error('provide --ngspice PATH or NGSPICE; nothing is downloaded automatically')
    report=verify(args.ngspice)
    if args.report:
        args.report.parent.mkdir(parents=True,exist_ok=True);args.report.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,indent=2))
