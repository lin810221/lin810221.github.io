"""CircuitBench: loaded RC network checked by DC, AC and time-domain models."""
import argparse
import cmath
import csv
import hashlib
import json
import math
import platform
from pathlib import Path
from circuit_core import Circuit, Part, first_order


def analyze():
    rs, load, cap, source = 1000.0, 10000.0, 1e-6, 5.0
    network = lambda drive: Circuit([Part('V1','in','0',drive),Part('R1','in','out',rs),Part('R2','out','0',load),Part('C1','out','0',cap)])
    dc = network(source).solve()
    gain, tau = load / (rs + load), (rs * load / (rs + load)) * cap
    cutoff = 1 / (2 * math.pi * tau)
    sweep=[]
    for i in range(61):
        frequency=10 ** (i / 15)
        answer=network(1).solve(frequency)
        value=answer['voltages']['out']
        expected=gain / (1 + 2j * math.pi * frequency * tau)
        if abs(value-expected)>1e-10 or abs(answer['power_sum'])>1e-10:
            raise AssertionError('AC model consistency failure')
        sweep.append({'frequency_hz':frequency,'real':value.real,'imag':value.imag,'magnitude':abs(value),'phase_deg':math.degrees(cmath.phase(value))})
    transient=[{'time_s':i*tau/20,'voltage_v':first_order(i*tau/20,0,source*gain,tau)} for i in range(161)]
    if not math.isclose(dc['voltages']['out'].real,source*gain,rel_tol=1e-12):raise AssertionError('DC gain mismatch')
    return {'parameters':{'source_v':source,'series_ohm':rs,'load_ohm':load,'capacitance_f':cap},'dc_output_v':dc['voltages']['out'].real,'dc_current_a':dc['currents']['R1'].real,'power_balance_w':dc['power_sum'].real,'relative_residual':dc['relative_residual'],'dc_gain':gain,'tau_s':tau,'cutoff_hz':cutoff,'ac_sweep':sweep,'transient':transient}


def export(target):
    target=Path(target)
    target.mkdir(parents=True,exist_ok=False)
    data=analyze()
    for name,key in [('ac.csv','ac_sweep'),('step.csv','transient')]:
        with (target/name).open('w',encoding='utf-8',newline='') as handle:
            writer=csv.DictWriter(handle,fieldnames=list(data[key][0]));writer.writeheader();writer.writerows(data[key])
    summary={k:v for k,v in data.items() if k not in {'ac_sweep','transient'}}
    summary['baseline']={'python':platform.python_version(),'model':'ideal linear network, SI; AC RMS phasor convention','hardware':'not measured'}
    (target/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    (target/'README.md').write_text('# CircuitBench report\n\nIdeal loaded RC network, not a hardware measurement.\n\n'+f"DC output: {data['dc_output_v']:.9g} V\n\nTime constant: {data['tau_s']:.9g} s\n\nLoaded cutoff: {data['cutoff_hz']:.9g} Hz\n\n"+'ac.csv uses a 1-unit AC source; step.csv uses a 5 V step and zero initial capacitor voltage.\n',encoding='utf-8')
    manifest={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(target.iterdir()) if p.is_file()}
    (target/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    return summary


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args();print(json.dumps(export(args.output),indent=2))
