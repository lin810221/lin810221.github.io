"""Execute actual 1D equilibrium PN Poisson grid study; never overwrite reports."""
import argparse
import csv
import hashlib
import json
import platform
from pathlib import Path
from device_core import depletion,solve_pn

SOURCE_FILES=['device_core.py','devicebench.py','run_models.py','test_examples.py']


def run(output):
    output=Path(output)
    if output.exists():raise FileExistsError('choose a new output directory')
    output.mkdir(parents=True)
    records=[]
    for nodes in [257,513,1025]:
        junction=solve_pn(nodes)
        result=junction.diagnostics();result['nodes']=nodes
        with (output/f'pn-{nodes}.csv').open('w',encoding='utf-8',newline='') as f:
            writer=csv.writer(f);writer.writerow(['x_m','potential_V','n_m3','p_m3','net_doping_m3'])
            writer.writerows(zip(junction.x,junction.psi,junction.electrons,junction.holes,junction.doping))
        with (output/f'field-{nodes}.csv').open('w',encoding='utf-8',newline='') as f:
            writer=csv.writer(f);writer.writerow(['x_mid_m','field_V_m'])
            writer.writerows(((junction.x[i]+junction.x[i+1])/2,e) for i,e in enumerate(junction.field_edges))
        if result['normalized_residual']>=2e-10 or result['gauss_error']>=1e-8:raise AssertionError(result)
        records.append(result)
    ref=solve_pn(2049)
    errors=[max(abs(v-ref.psi[i*(2048//(r['nodes']-1))]) for i,v in enumerate(solve_pn(r['nodes']).psi)) for r in records]
    if not(errors[2]<errors[1]<errors[0]):raise AssertionError('grid error did not decrease')
    dep=depletion()
    root=Path(__file__).resolve().parent
    report=dict(model='1D equilibrium Poisson, Boltzmann, fully ionized, 300 K silicon',
                python=platform.python_version(),temperature_K=300,ni_m3=1e16,na_m3=1e22,nd_m3=1e23,
                half_length_m=1.2e-6,eps_relative=11.7,reference_nodes=2049,
                grid_records=records,potential_max_difference_to_reference_V=errors,
                depletion=dep,depletion_peak_relative_difference=abs(records[-1]['peak_field']/dep['emax']-1),
                source_hash_mode='SHA256 of UTF-8 source with CRLF normalized to LF',
                source_sha256={name:hashlib.sha256((root/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for name in SOURCE_FILES},
                limits=['no applied bias','no current continuity solve','no degeneracy','no quantum confinement','no measured hardware'])
    (output/'summary.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    manifest={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(output.iterdir()) if p.is_file()}
    (output/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',required=True)
    args=parser.parse_args();print(json.dumps(run(args.output),indent=2,allow_nan=False))
