"""AnalogBench: a real ngspice CE preamplifier, plus an explicitly approximate hand model."""
import argparse
import cmath
import csv
import hashlib
import json
import math
from pathlib import Path
from analog_core import bjt_bias,ce_gain,parallel,harmonics,interpolate
from spice_runner import run
ROOT=Path(__file__).resolve().parent


def hand_analysis():
    bias=bjt_bias();gain=ce_gain(bias['gm_s'],100,parallel(3300,10000),100,1000,parallel(68000,15000))
    return {'bias':bias,'midband_gain_approx':gain['source_gain'].real,'input_ohm_approx':gain['input_ohm'].real,'scope':'hand model neglects Early effect, junction capacitance and finite bypass/coupling impedances; NOT a simulation'}


def netlist(amplitude):
    if amplitude not in {.005,.2}:raise ValueError('only the two reviewed amplitude fixtures are accepted')
    return (ROOT/'netlists/analogbench.cir').read_text(encoding='ascii').replace('.param AMP=.005','.param AMP='+str(amplitude))


def analyze(executable):
    small=run(executable,netlist(.005));large=run(executable,netlist(.2));bias=small['op.dat'][-1]
    vb,vc,ve,supply_current=bias[1:]
    ic=(9-vc)/3300;ib=(9-vb)/68000-vb/15000;ie=ve/1000
    if not (0<ve<vb<vc<9) or abs(ie-ic-ib)>1e-8:raise AssertionError('DC region/KCL failure')
    ac=small['ac.dat'];nearest=min(ac,key=lambda row:abs(math.log(row[0]/1000)));gain=complex(nearest[1],nearest[2])
    # Four coherent periods after settling; SPICE's adaptive times are interpolated.
    count=4096;times=[.056+.004*i/count for i in range(count)]
    fits={}
    for label,data in [('small',small),('large',large)]:
        samples=interpolate(data['tran.dat'],times);fits[label]=harmonics(samples,cycles=4,count=8)
    if not math.isclose(fits['small']['peak_amplitudes'][0],.005*abs(gain),rel_tol=.02):raise AssertionError('small-signal AC/transient gain mismatch')
    if fits['large']['thd']<=fits['small']['thd']*3:raise AssertionError('large-signal fixture should demonstrate increased distortion')
    spectrum=small['noise.dat'];noise_power=sum((b[0]-a[0])*(a[1]**2+b[1]**2)/2 for a,b in zip(spectrum,spectrum[1:]))
    summary={'dc':{'vb_v':vb,'vc_v':vc,'ve_v':ve,'vce_v':vc-ve,'ic_a':ic,'ib_a':ib,'ie_a':ie,'kcl_residual_a':ie-ic-ib,'supply_power_w':-9*supply_current},'ac_1khz':{'gain_real':gain.real,'gain_imag':gain.imag,'magnitude':abs(gain),'phase_deg':math.degrees(cmath.phase(gain))},'transient':fits,'noise':{'integrated_output_rms_v':math.sqrt(noise_power),'band_hz':[spectrum[0][0],spectrum[-1][0]],'method':'trapezoid of output density squared on simulated frequency grid; finite band, teaching model'},'hand':hand_analysis(),'scope':'actual ngspice47, original QP teaching model; not 2N3904 manufacturer qualification or hardware measurement'}
    tables={'ac.csv':[['frequency_hz','real_gain','imag_gain'],*ac],'small-transient.csv':[['time_s','output_v'],*small['tran.dat']],'large-transient.csv':[['time_s','output_v'],*large['tran.dat']],'noise.csv':[['frequency_hz','density_v_sqrt_hz'],*spectrum]}
    return summary,tables


def export(target,executable=None):
    target=Path(target);target.mkdir(parents=True,exist_ok=False)
    if executable:summary,tables=analyze(executable)
    else:summary={'hand':hand_analysis(),'simulation':'not run; supply --ngspice PATH for actual nonlinear DC/AC/transient/noise'};tables={}
    for name,rows in tables.items():
        with (target/name).open('w',encoding='utf-8',newline='') as f:csv.writer(f).writerows(rows)
    (target/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    (target/'README.md').write_text('# AnalogBench report\n\n'+('Actual ngspice47 teaching-model simulations.\n' if executable else 'Hand approximations only; simulation not run.\n')+'\nNo hardware measurements or manufacturer model qualification.\n\nTransient files contain sinusoidal-input responses after settling.\n',encoding='utf-8')
    manifest={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(target.iterdir()) if p.is_file()}
    (target/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    return summary


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--ngspice');a=p.parse_args();print(json.dumps(export(a.output,a.ngspice),indent=2))
