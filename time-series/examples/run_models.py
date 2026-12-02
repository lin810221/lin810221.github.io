"""Small independent CLI entrypoints; scientific entries need requirements.txt."""
import argparse,json,math
from ts_core import *

def library(name):
    from scientific_models import dataset,fit_forecast,decomposition,stationarity,multivariate,volatility
    y=[r['value'] for r in dataset(180,break_at=None)]
    if name=='stl':return decomposition(y)
    if name=='stationarity':return stationarity(difference(y,12))
    if name=='var':return multivariate()
    if name=='volatility':return volatility()
    return fit_forecast(y,12,{'ets':'holtwinters','ml':'ridge'}.get(name,name))

MODELS={
 'difference':lambda:dict(difference=difference([2,5,9,14]),restored=invert_difference([14],[6,7])),
 'acf':lambda:dict(acf=acf([1,2,1,0,-1,0,1,2],4),pacf=pacf([1,2,1,0,-1,0,1,2],4)),
 'baselines':lambda:{k:baseline([1,2,3,4,5,6],6,k,3) for k in ['mean','naive','seasonal','drift']},
 'metrics':lambda:accuracy([10,12,14],[9,13,12],[1,2,4,5],1),
 'scores':lambda:dict(pinball=pinball([0,3],[1,1],.8),interval=interval_score([0,2,5],[0,0,0],[3,3,3],.1)),
 'backtest':lambda:origins(36,12,3,6,1,12),
 'ses':lambda:ses([10,12,11,15],.5),
 'holt':lambda:holt([1,2,3,4,5],.3,.1,.9,6),
 'ar1':lambda:ar1_forecast(4,0,.7,1,12),
 'simulation':lambda:ar1_simulate(.7,50,19),
 'kalman':lambda:kalman_local([1,2,None,3,2],.1,1,0,1),
 'spectrum':lambda:periodogram([math.sin(2*math.pi*t/12) for t in range(60)]),
 'garch':lambda:garch_variance([1,-1,3,.2,-.1]),
 'features':lambda:lag_rows(range(20),[1,3],2,3),
 'blocks':lambda:block_resample(list(range(12)),3,19),
 'conformal':lambda:dict(radius=conformal_radius([.1,.4,.6,.8,1,1.2,1.5,1.8,2],.2)),
 'hierarchy':lambda:reconcile([100,60,50],[4,1,1]),
 'intermittent':lambda:croston([0,0,4,0,0,0,6,0,3],.2),
 'cusum':lambda:cusum([0]*10+[2]*8),
 'vintages':lambda:availability([{'event':0,'release':1,'value':10},{'event':0,'release':4,'value':12},{'event':1,'release':2,'value':11}],2),
}
for name in ['stl','arima','sarima','dynamic','ets','ml','var','volatility','stationarity']:MODELS[name]=lambda name=name:library(name)
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('model',nargs='?',choices=MODELS);parser.add_argument('--list',action='store_true');args=parser.parse_args()
    if not args.list and args.model is None:parser.error('Choose a model or --list')
    print(json.dumps(list(MODELS) if args.list else MODELS[args.model](),indent=2,allow_nan=False))
