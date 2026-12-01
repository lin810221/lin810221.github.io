"""Execute original synthetic thermal, test-screening and censored-life analyses."""
from pathlib import Path
import argparse,csv,hashlib,json,platform
from package_core import thermal_transient,thermal_steady,km,weibull_fit,classify


def synthetic_life():
    rows=[]
    for i in range(64):
        p=(((i*17)%64)+.5)/64
        latent=1600*(-__import__('math').log1p(-p))**(1/1.8)
        stop=900+225*(i%5)
        rows.append({'unit':f'L{i+1:03d}','time_h':min(latent,stop),'event':int(latent<=stop),'planned_stop_h':stop})
    return rows


def synthetic_screen():
    return [{'unit':f'T{i+1:03d}','true_v':.925+.0025*i,
             'measured_v':.925+.0025*i+[-.018,.006,.018,-.006,0][i%5]} for i in range(61)]


def execute(output):
    out=Path(output)
    if out.exists():raise FileExistsError('Choose a fresh output directory')
    out.mkdir(parents=True)
    def write_json(name,data):
        (out/name).write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n')
    def write_csv(name,rows):
        with (out/name).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
    life=synthetic_life();records=[(r['time_h'],r['event']) for r in life]
    fit=weibull_fit(records);wrong=weibull_fit([(t,1) for t,e in records if e])
    survival=km(records)
    thermal=thermal_transient(duration=600,dt=2);ref=thermal_transient(duration=600,dt=.5)
    convergence=[]
    for step in [4,2,1]:
        rows=thermal_transient(duration=600,dt=step)
        error=max(abs(r['junction_rise_k']-ref[round(r['time_s']/.5)]['junction_rise_k']) for r in rows)
        convergence.append({'step_s':step,'nodes':len(rows),'max_junction_difference_to_half_second_k':error,'max_discrete_balance_error_j':max(abs(r['balance_j']) for r in rows)})
    screen=synthetic_screen();pairs=[(r['true_v'],r['measured_v']) for r in screen]
    sweep=[{'guard_v':i*.002,**classify(pairs,guard=i*.002)} for i in range(11)]
    source=Path(__file__).parent
    summary={'provenance':'Original deterministic synthetic teaching inputs; NOT measured package, ATE or reliability observations',
             'python':platform.python_version(),'life_units':len(life),'life_failures':fit['failures'],'life_censored':fit['censored'],
             'right_censored_weibull_mle':fit,'incorrect_dropped_censor_fit':wrong,
             'thermal_rows':len(thermal),'thermal_steady':thermal_steady(),'thermal_convergence':convergence,
             'thermal_reference_step_s':.5,'screening_units':len(screen),'guard_sweep':sweep,
             'source_hash_mode':'SHA256 of UTF-8 sources with CRLF normalized to LF',
             'source_sha256':{name:hashlib.sha256((source/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for name in ['package_core.py','packagebench.py','run_models.py','test_examples.py']},
             'limits':['no package fabrication','no physical ATE','no measured material parameters','no standards qualification','no validated field-lifetime extrapolation','thermal reference is a finer numerical grid, not an analytic solution','synthetic truth labels are available only for teaching screening error denominators']}
    for name,rows in [('life.csv',life),('kaplan_meier.csv',survival),('thermal.csv',thermal),('convergence.csv',convergence),('screening.csv',screen),('guard_sweep.csv',sweep)]:write_csv(name,rows)
    write_json('summary.json',summary)
    write_json('manifest.json',{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(out.iterdir())})
    return summary


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True);a=p.parse_args()
    print(json.dumps(execute(a.output),ensure_ascii=False,indent=2,allow_nan=False))
