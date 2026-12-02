"""Independent Python fixtures for bounded browser time-series calculations."""
from pathlib import Path
import argparse,json,math,sys
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'time-series/examples'))
import ts_core as t
def vectors():
 rows=[]
 def add(name,args,expected):rows.append(dict(name=name,args=args,expected=expected))
 for x,lag,order in [([1,3,6,10],1,1),([0,1,4,9,16],1,2),([1,2,3,4,2,3,4,5],4,1)]:add('difference',[x,lag,order],t.difference(x,lag,order))
 for last,changes,lag in [([14],[6,7],1),([1,2,3],[1,1,1,1],3)]:add('invert',[last,changes,lag],t.invert_difference(last,changes,lag))
 for x in [[1,-1,1,-1],[1,2,0,3,1,4],[2,-1,4,3,0,1,2,5]]:
  add('mean',[x],t.mean(x));add('acf',[x,3],t.acf(x,3));add('pacf',[x,3],t.pacf(x,3));add('ljung',[x,2],t.ljung_box(x,2))
 for kind in ['mean','naive','drift','seasonal']:add('baseline',[[1,3,2,4,6,5],8,kind,3],t.baseline([1,3,2,4,6,5],8,kind,3))
 for args in [([1,4],[2,2],[1,2,3],1),([0,2],[1,1],[3,3],1)]:add('accuracy',list(args),t.accuracy(*args))
 for q in [.2,.5,.8]:add('pinball',[[0,3],[1,1],q],t.pinball([0,3],[1,1],q))
 for alpha in [.1,.2]:add('intervalScore',[[0,5],[0,0],[3,3],alpha],t.interval_score([0,5],[0,0],[3,3],alpha))
 for gap,window in [(0,None),(2,12)]:add('origins',[36,12,3,6,gap,window],t.origins(36,12,3,6,gap,window))
 for alpha in [0,.3,1]:add('ses',[[10,14,12,18],alpha],t.ses([10,14,12,18],alpha))
 for phi in [.5,.9,1]:add('holt',[[1,2,3,4,5],.3,.1,phi,6],t.holt([1,2,3,4,5],.3,.1,phi,6))
 for phi in [-.7,0,.7,.9]:add('ar1',[4,0,phi,1,12],t.ar1_forecast(4,0,phi,1,12))
 for q,r in [(0,1),(.1,1),(1,.1)]:add('kalman',[[1,2,None,3,2],q,r,0,1],t.kalman_local([1,2,None,3,2],q,r,0,1))
 for n,period in [(24,6),(25,5),(120,12)]:
  x=[math.cos(2*math.pi*i/period) for i in range(n)];add('periodogram',[x],t.periodogram(x))
 for args in [([0,0,3,0],.1,.1,.8,1),([1,-2,1],.2,.2,.5,2)]:add('garch',list(args),t.garch_variance(*args))
 for next in [1,4]:add('garchForecast',[next,.1,.1,.8,12],t.garch_forecast(next,.1,.1,.8,12))
 for h in [1,2,4]:add('lagRows',[list(range(15)),[1,3],h,3],t.lag_rows(range(15),[1,3],h,3))
 for n,alpha in [(9,.2),(3,.1),(19,.1)]:add('conformal',[[i/10 for i in range(1,n+1)],alpha],t.conformal_radius([i/10 for i in range(1,n+1)],alpha))
 for base,w in [([100,60,50],[4,1,1]),([100,60,40],[1,1,1]),([70,60,50],[8,1,1])]:add('reconcile',[base,w],t.reconcile(base,w))
 for x in [[0,0,0],[2,2,2],[0,0,4,0,0,0,6,0,3]]:add('croston',[x,.2],t.croston(x,.2))
 for shift in [0,2,-2]:add('cusum',[[0]*5+[shift]*6,0,.5,5],t.cusum([0]*5+[shift]*6,0,.5,5))
 for v in [0,1,2]:add('lognormal',[0,v],t.lognormal_mean(0,v))
 versions=[{'event':0,'release':1,'value':10},{'event':0,'release':4,'value':12},{'event':1,'release':2,'value':11}]
 for origin in [0,2,5]:add('availability',[versions,origin],t.availability(versions,origin))
 return rows
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);args=p.parse_args();args.output.parent.mkdir(parents=True,exist_ok=True);result=vectors();args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(len(result),'time-series browser fixtures')
