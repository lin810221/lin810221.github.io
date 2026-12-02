"""Reproducible synthetic rolling-origin study with validation-only model selection."""
from pathlib import Path
import argparse,csv,hashlib,json,platform
from ts_core import *
from scientific_models import dataset,fit_forecast,decomposition,stationarity,multivariate,volatility,versions

METHODS=['naive','seasonal','drift','ses','holt','holtwinters','arima','sarima','dynamic','ridge','forest']
def rank_validation(fold_scores):
    methods=sorted({r['method'] for r in fold_scores if r['phase']=='validation'})
    if not methods:raise ValueError('Validation scores required')
    result=[{'method':m,'validation_mean_fold_rmse':mean([r['rmse'] for r in fold_scores if r['phase']=='validation' and r['method']==m])} for m in methods]
    return sorted(result,key=lambda r:(r['validation_mean_fold_rmse'],r['method']))
def predict(train,horizon,method):
    if method in ['naive','seasonal','drift']:return {'mean':baseline(train,horizon,method,12),'lower':None,'upper':None,'warnings':[],'aic':None}
    if method=='ses':return {'mean':[ses(train,.3)['forecast']]*horizon,'lower':None,'upper':None,'warnings':[],'aic':None}
    if method=='holt':return {'mean':holt(train,.3,.1,.95,horizon)['forecast'],'lower':None,'upper':None,'warnings':[],'aic':None}
    return fit_forecast(train,horizon,method)

def run(output):
    output=Path(output)
    if output.exists():raise FileExistsError('Fresh output directory required')
    output.mkdir(parents=True);series=dataset();y=[r['value'] for r in series];predictions=[];fold_scores=[];warning_log=[];horizon=12
    for phase,ends in [('validation',[120,144,168]),('test',[192,204,216,228])]:
        for end in ends:
            train=y[:end];actual=y[end:end+horizon]
            for method in METHODS:
                p=predict(train,horizon,method);metrics=accuracy(actual,p['mean'],train,12);pi=None if p['lower'] is None else interval_score(actual,p['lower'],p['upper'],.1)
                fold_scores.append({'phase':phase,'origin':end-1,'train_end_exclusive':end,'method':method,**metrics,'coverage90':'' if pi is None else pi['coverage'],'interval_score90':'' if pi is None else pi['score'],'aic_train':'' if p['aic'] is None else p['aic']})
                for h,(observed,estimate) in enumerate(zip(actual,p['mean']),1):predictions.append({'phase':phase,'origin':end-1,'target':end+h-1,'horizon':h,'method':method,'actual':observed,'predicted':estimate,'error':observed-estimate,'lower90':'' if p['lower'] is None else p['lower'][h-1],'upper90':'' if p['upper'] is None else p['upper'][h-1]})
                for note in p['warnings']:warning_log.append({'phase':phase,'origin':end-1,'method':method,**note})
    ranking=rank_validation(fold_scores);selected=ranking[0]['method'];by_horizon=[]
    for method in METHODS:
        for h in range(1,13):
            rows=[r for r in predictions if r['phase']=='test' and r['method']==method and r['horizon']==h];by_horizon.append({'method':method,'horizon':h,**accuracy([r['actual'] for r in rows],[r['predicted'] for r in rows])})
    stl=decomposition(y[:192]);decomp=[{'t':t,'value':y[t],'trend':stl['trend'][t],'seasonal':stl['seasonal'][t],'residual':stl['residual'][t]} for t in range(192)]
    d=stationarity(difference(y[:192],12));mv=multivariate();g=volatility();kal=kalman_local([None if i in [15,16] else v for i,v in enumerate(y[:60])],.1,1.44,30,5)
    spectral=periodogram([math.sin(2*math.pi*t/12) for t in range(120)]);garch=[{'horizon':h+1,'variance':v} for h,v in enumerate(g['variance_forecast'])]
    vintage_rows=[{'event':t,'release':t+1,'value':v} for t,v in enumerate(y[:20])]+[{'event':t,'release':t+4,'value':v+.5} for t,v in enumerate(y[:20])]
    datasets={'series':series,'predictions':predictions,'fold_scores':fold_scores,'validation_ranking':ranking,'by_horizon':by_horizon,'decomposition':decomp,'kalman':kal,'periodogram':spectral,'volatility':garch,'vintages':vintage_rows}
    for name,rows in datasets.items():
        with (output/f'{name}.csv').open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
    names=['ts_core.py','scientific_models.py','forecastbench.py','run_models.py','test_core.py','test_scientific.py','requirements.txt','requirements-lock.txt'];sources={name:hashlib.sha256((Path(__file__).parent/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for name in names}
    summary={'provenance':'Original synthetic monthly DGP; not business observations, a real policy effect or trading evidence','python':platform.python_version(),'packages':versions(),'n':240,'period':12,'seed':20261202,'validation_train_sizes':[120,144,168],'test_train_sizes':[192,204,216,228],'horizon':12,'models':METHODS,'selected_by_validation':selected,'selection_criterion':'mean of three validation fold RMSE values, not test ranking','validation_ranking':ranking,'stl_train_only_reconstruction_error':stl['max_reconstruction_error'],'stationarity_seasonal_difference':d,'multivariate':mv,'garch':g,'warnings':warning_log,'source_sha256':sources,'source_hash_mode':'SHA256 with source CRLF normalized to LF','limits':['fixed candidate hyperparameters; no broad search or real-business performance claim','model selection uses validation only; all candidates shown on final test for teaching','test origins update with newly observed data; never use later labels at an earlier origin','calendar predictors are truly known future harmonics; no observed future weather','state-space intervals are conditional 90 percent Gaussian intervals, not parameter/structural uncertainty coverage','full-training STL is descriptive and never a past-origin forecast feature','VAR and Granger are predictive, not identified structural effects','no neural or foundation model training/external service/GPU executed']}
    (output/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n');manifest={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(output.iterdir())};(output/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n');return summary

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args();print(json.dumps(run(args.output),indent=2,allow_nan=False))
