"""Run only the bundled reviewed circuits, with explicit ngspice47 path."""
import json
import math
import re
import shutil
import subprocess
from pathlib import Path
from uuid import uuid4
from analog_core import *
ROOT=Path(__file__).resolve().parent


def parse_table(path):
    raw=path.read_bytes()
    if len(raw)>4_000_000:raise ValueError('simulation output exceeds teaching budget')
    rows=[]
    for line in raw.decode('ascii').splitlines():
        if re.match(r'^\s*[+-]?(?:\d|\.)',line):
            row=[float(v) for v in line.split()]
            if not all(math.isfinite(v) for v in row):raise ValueError('nonfinite SPICE data')
            rows.append(row)
    if not rows:raise ValueError('no SPICE data')
    return rows


def run(executable,netlist):
    executable=str(Path(executable).resolve(strict=True))
    version=subprocess.run([executable,'--version'],capture_output=True,text=True,timeout=10,check=True)
    if not re.search(r'ngspice-47\b',version.stdout+version.stderr):raise ValueError('this baseline requires ngspice47')
    scratch=ROOT/'.runtime'/uuid4().hex;scratch.mkdir(parents=True)
    try:
        (scratch/'circuit.cir').write_text(netlist,encoding='ascii');shutil.copyfile(ROOT/'teaching.lib',scratch/'teaching.lib')
        result=subprocess.run([executable,'-n','-b','circuit.cir'],cwd=scratch,capture_output=True,text=True,timeout=40)
        if result.returncode:raise RuntimeError((result.stdout+result.stderr)[-2000:])
        tables={p.name:parse_table(p) for p in scratch.glob('*.dat')}
        if not tables:raise RuntimeError('no output tables: '+(result.stdout+result.stderr)[-2000:])
        return tables
    finally:
        assert scratch.resolve().is_relative_to((ROOT/'.runtime').resolve());shutil.rmtree(scratch)


def verify(executable):
    reports=[]
    for case in json.loads((ROOT/'netlists/cases.json').read_text(encoding='utf-8')):
        name=case['name']
        if not re.fullmatch('[a-z_]+',name):raise ValueError('invalid fixed fixture name')
        files=run(executable,(ROOT/'netlists'/f'{name}.cir').read_text(encoding='ascii'))
        if 'result.dat' not in files:raise RuntimeError(name+': required result.dat missing')
        rows=files['result.dat'];a=rows[-1][1:];error=0
        if name=='diode_dc':
            d=diode_bias();expected=[d['voltage_v'],-d['current_a']]
        elif name=='diode_ac':expected=[thermal_voltage()/(.001+1e-12),0]
        elif name=='bjt_bias':
            d=bjt_bias();expected=[d['vb_v'],d['vc_v'],d['ve_v']]
        elif name in {'ce_degenerated','ce_bypassed','emitter_follower'}:
            d=bjt_base_bias(1.6,0,9,3300,1000);gm=d['gm_s'];beta=100
            z=1000 if name!='ce_bypassed' else 1/(.001+2j*math.pi*1000)
            v=ce_gain(gm,beta,3300,z)['base_gain'] if name!='emitter_follower' else (gm+gm/beta)*1000/(1+(gm+gm/beta)*1000)
            expected=[complex(v).real,complex(v).imag]
        elif name=='differential_pair':
            d=diff_pair(.02);expected=[9-3300*d['ic1_a'],9-3300*d['ic2_a']];a=a[:2]
        elif name=='current_mirror':expected=[-mirror(.001)];a=a[:1]
        elif name in {'mos_saturation','mos_triode'}:expected=[-mos_current(1.5,3 if name=='mos_saturation' else .1)['id_a']]
        elif name=='mos_transconductance':expected=[-mos_current(1.5,3)['gm_s'],0]
        elif name=='source_follower':
            d=mos_follower();expected=[d['gain'],0]
            if abs(files['bias.dat'][-1][1]-d['source_v'])>1e-5:raise AssertionError('MOS bias mismatch')
        elif name in {'opamp_bandwidth','sallen_key'}:
            fn=opamp_closed if name=='opamp_bandwidth' else sallen_key
            error=max(abs(complex(row[1],row[2])-fn(row[0])) for row in rows)
            if error>1e-5:raise AssertionError((name,error))
            expected=None
        elif name=='resistor_noise':
            density=math.sqrt(4*KB*300*1000)
            error=max(abs(row[1]-density/math.hypot(1,2*math.pi*row[0]*1e-6)) for row in rows)
            if error>1e-13:raise AssertionError((name,error))
            expected=None
        elif name=='bridge':
            settled=[row[1] for row in rows if row[0]>=.20]
            if not 3<min(settled)<max(settled)<5:raise AssertionError((name,min(settled),max(settled)))
            expected=None
        elif name=='clipper':
            values=[r[1] for r in rows]
            if not -.8<min(values)<-.4 or not .4<max(values)<.8 or abs(max(values)+min(values))>.01:raise AssertionError((name,min(values),max(values)))
            expected=None
        elif name=='zener':
            if not 4.7<a[0]<5.5 or a[1]>=0:raise AssertionError((name,a))
            expected=None
        elif name=='cmos_inverter':
            if abs(rows[0][1]-5)>.001 or abs(rows[-1][1])>.001 or any(b[1]>a[1]+1e-6 for a,b in zip(rows,rows[1:])):raise AssertionError(name)
            expected=None
        else:raise ValueError(name)
        if expected is not None:
            if len(a)!=len(expected):raise AssertionError((name,'column count',a,expected))
            error=max(abs(x-y) for x,y in zip(a,expected))
            if any(not math.isclose(x,y,rel_tol=5e-5,abs_tol=2e-6) for x,y in zip(a,expected)):raise AssertionError((name,a,expected,error))
        units={'diode_dc':['V','A'],'diode_ac':['ohm','ohm'],'bjt_bias':['V','V','V'],'differential_pair':['V','V'],'current_mirror':['A'],'mos_saturation':['A'],'mos_triode':['A'],'mos_transconductance':['A/V','A/V']}.get(name,['V/V']*len(a))
        comparisons=[{'actual':x,'expected':y,'absolute_error':abs(x-y),'unit':unit} for x,y,unit in zip(a,expected,units)] if expected is not None else []
        analytic=expected is not None or name in {'opamp_bandwidth','sallen_key','resistor_noise'}
        error_unit=('V/sqrt(Hz)' if name=='resistor_noise' else 'V/V' if name in {'opamp_bandwidth','sallen_key'} else units[0] if len(set(units))==1 else None) if analytic else None
        reports.append({'case':name,'rows':len(rows),'kind':case['kind'],'acceptance':'analytic value' if expected is not None or name in {'opamp_bandwidth','sallen_key','resistor_noise'} else 'declared operating bounds','comparisons':comparisons,'max_absolute_error':error if error_unit is not None else None,'error_unit':error_unit,'scope':case['scope']})
    return {'baseline':'ngspice47, 300 K, original teaching models','cases':reports,'result':'PASS','hardware':'not measured'}


if __name__=='__main__':
    import argparse,os
    p=argparse.ArgumentParser();p.add_argument('--ngspice',default=os.environ.get('NGSPICE'));p.add_argument('--report',type=Path);args=p.parse_args()
    if not args.ngspice:p.error('provide --ngspice PATH or NGSPICE; no automatic download')
    data=verify(args.ngspice)
    if args.report:args.report.parent.mkdir(parents=True,exist_ok=True);args.report.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(data,indent=2))
