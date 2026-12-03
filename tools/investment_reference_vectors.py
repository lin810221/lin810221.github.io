"""Independent Python references for browser investment laboratories."""
from pathlib import Path
import argparse,json,math,statistics,sys
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'investing/examples'))
import investment_core as f
SAMPLES=[[.1,-.1,.05,-.02],[.01,.01,.01,.01],[0,-.15,-.05,.1]]
def vectors():
    out=[]
    def add(id,x,y,values):out.append(dict(id=id,x=x,y=y,values=values))
    for x,y in [(10,200),(1,50),(30,300)]:add('required',x,y,[100*((y/100)**(1/x)-1),y])
    for x,y in [(5,10),(-5,30),(0,1)]:add('time',x,y,[f.future(100,x/100,y),f.present(100,x/100,y)])
    for x,y in [(95,10),(50,0),(150,20)]:add('total',x,y,[100*f.total_return(100,x,y,1),x+y-1])
    for x in range(3):
        for y in [50,75,95]:
            t=f.historical_tail(SAMPLES[x],y/100);add('tail',x,y,[100*f.drawdowns(SAMPLES[x])['maximum_drawdown'],100*t['var_loss'],100*t['es_loss']])
    for x,y in [(-10,2),(-30,3),(30,1)]:add('leverage',x,y,[y*x-(y-1)*2,2])
    for x,y in [(5,5),(0,1),(15,10)]:
        b=f.bond(1000,.04,x/100,y);add('bond',x,y,[b['price'],b['modified'],b['convexity']])
    for x,y in [(8,2),(4,8),(4,4),(15,-1)]:add('gordon',x,y,[f.gordon(3,x/100,y/100) if x>y else None])
    for x,y in [(10.5,10),(8,12),(12,8)]:add('premium',x,y,[100*(x-y)/y,100*(y/x-1)])
    for x,y in [(50,4),(0,2),(100,10)]:
        w=x/100;h=w*w+(1-w)**2/(y-1);add('concentration',x,y,[h,1/h])
    for x in [0,50,100]:
        for y in [-1,0,1]:
            z=f.two_asset(x/100,.2,.1,y);add('two',x,y,[100*z['expected'],100*z['volatility']])
    for x,y in [(20,0),(10,1),(0,-1),(40,1)]:
        z=f.min_variance(x/100,.1,y);add('minimum',x,y,[100*z['weight'],100*f.two_asset(z['weight'],x/100,.1,y)['volatility'],1 if z['degenerate'] else 0])
    for x,y in [(1.2,7),(-.5,15),(2,0)]:add('capm',x,y,[100*f.capm(.02,x,y/100),y-2])
    for x,y in [(10,-20),(0,-50),(40,-50),(40,0)]:
        ends=[];unmet=[]
        for rs in [[y/100,1/(1+y/100)-1],[1/(1+y/100)-1,y/100]]:
            v=100;u=0
            for r in rs:z=f.apply_flow([v],-x);u+=z['unmet'];v=sum(z['holdings'])*(1+r)
            ends.append(v);unmet.append(u)
        add('sequence',x,y,ends+unmet)
    for x,y in [(50,0),(0,-1),(100,1),(25,-.5)]:
        w=x/100;s=f.two_asset(w,.2,.1,y)['volatility'];c=y*.2*.1;add('budget',x,y,[100*w*(.04*w+c*(1-w))/s,100*(1-w)*(c*w+.01*(1-w))/s,100*s] if s else [None,None,0])
    for x,y in [(10,-5),(-30,-20),(30,20)]:add('currency',x,y,[100*f.fx(x/100,y/100),x+y])
    for x,y in [(1,20),(0,30),(2,1)]:
        net=f.fee_path(100000,.05,x/100,y);gross=f.future(100000,.05,y);add('fees',x,y,[net,gross,gross-net])
    for x,y in [(700,1),(0,2),(1000,0),(600,1)]:
        z=f.rebalance([x,1000-x],[.6,.4],y/100);add('rebalance',x,y,[*z['holdings'],z['fee'],z['wealth']])
    for x in range(3):
        for y in [0,.1,2]:
            z=f.active_risk(SAMPLES[x],[.01,.01,0,.02]);add('performance',x,y,[f.sharpe(SAMPLES[x],y/100),z['tracking_error']*100,z['information_ratio']])
    for x,y in [(100,200),(0,300),(200,0),(200,100)]:
        z=f.apply_flow([x],-y,.01);add('withdrawal',x,y,[-z['actual_flow'],z['fee'],z['unmet'],sum(z['holdings'])])
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args();v=vectors();a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(v,allow_nan=False,indent=2)+'\n',encoding='utf-8');print(len(v),'investment browser fixtures')
