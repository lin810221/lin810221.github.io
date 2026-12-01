"""Actual QR regression and multi-response window on explicit synthetic data."""
import argparse,csv,hashlib,json,platform
from pathlib import Path
from fab_core import synthetic_design,coded_features,synthetic_truth,qr_fit,predict,process_window
SOURCES=['fab_core.py','fabbench.py','run_models.py','test_examples.py']


def write_json(path,value):path.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n')


def write_csv(path,rows):
    with path.open('w',encoding='utf-8',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n');writer.writeheader();writer.writerows(rows)


def run(output):
    output=Path(output)
    if output.exists():raise FileExistsError('choose a new output directory')
    output.mkdir(parents=True)
    rows=synthetic_design();x=[coded_features(r['dose_coded'],r['focus_coded']) for r in rows]
    fits={name:qr_fit(x,[r[name] for r in rows]) for name in ['cd_nm','resist_nm']}
    linear=qr_fit([coded_features(r['dose_coded'],r['focus_coded'],False) for r in rows],[r['cd_nm'] for r in rows])
    holdouts=[]
    for d,f in [(-.75,-.25),(-.25,.5),(.2,-.6),(.7,.35),(.1,.9)]:
        cd,resist=synthetic_truth(d,f)
        holdouts.append(dict(dose_coded=d,focus_coded=f,cd_truth_nm=cd,resist_truth_nm=resist,
                             cd_quadratic_nm=predict(fits['cd_nm']['coefficients'],d,f),
                             cd_linear_nm=predict(linear['coefficients'],d,f),
                             resist_quadratic_nm=predict(fits['resist_nm']['coefficients'],d,f)))
    grid=process_window(fits['cd_nm']['coefficients'],fits['resist_nm']['coefficients'])
    passing=sum(r['passes'] for r in grid)
    error=max(abs(r['cd_quadratic_nm']-r['cd_truth_nm']) for r in holdouts)
    linear_error=max(abs(r['cd_linear_nm']-r['cd_truth_nm']) for r in holdouts)
    if error>1e-10 or linear_error<.1 or not 0<passing<len(grid):raise AssertionError('synthetic reference checks failed')
    root=Path(__file__).resolve().parent
    report=dict(provenance='Original deterministic synthetic teaching data; NOT fab measurements',python=platform.python_version(),
                model='two coded factors, full quadratic QR regression, two responses',factor_range=[-1,1],
                design_rows=len(rows),distinct_settings=9,replicates=2,features=['intercept','dose','focus','dose_focus','dose_squared','focus_squared'],
                responses=fits,linear_cd=linear,holdout_rows=len(holdouts),quadratic_cd_max_error_nm=error,linear_cd_max_error_nm=linear_error,
                grid_points_per_axis=41,grid_rows=len(grid),passing_grid_points=passing,
                specifications=dict(cd_min_nm=38,cd_max_nm=42,resist_min_nm=75,classification_roundoff_tolerance_nm=1e-9),
                source_hash_mode='SHA256 of UTF-8 sources with CRLF normalized to LF',
                source_sha256={name:hashlib.sha256((root/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for name in SOURCES},
                limits=['synthetic response law known by construction','no process calibration','no physical lithography simulator','no wafer fabrication','grid-point fraction is not yield'])
    write_csv(output/'design.csv',rows);write_csv(output/'holdouts.csv',holdouts);write_csv(output/'window.csv',grid);write_json(output/'summary.json',report)
    manifest={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(output.iterdir()) if p.is_file()}
    write_json(output/'manifest.json',manifest)
    return report


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True);args=p.parse_args();print(json.dumps(run(args.output),indent=2,allow_nan=False))
