"""Independent Python numerical references for local fixed-income laboratories."""
from pathlib import Path
import argparse,json,math,sys
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'fixed-income/examples'))
import rates_core as f
C=f.Curve([1,2,3,4,5],[.02,.024,.028,.031,.034])
def vectors():
    out=[]
    def add(id,x,y,v):out.append(dict(id=id,x=x,y=y,values=v))
    for x,y in [(4,5),(0,1),(10,20),(.5,20)]:add('cashflows',x,y,[x,100,sum(v for t,v in f.bond_flows(100,x/100,y))])
    for x,y in [(45,4),(0,0),(180,10),(180,0)]:
        ai=f.accrued(100,y/100,2,x,180);add('accrued',x,y,[ai,99+ai])
    for x,y in [(5,5),(-5,20),(0,1),(15,20)]:
        p=f.price_yield(100,.04,y,x/100);add('price',x,y,[p,400/p,p-100])
    for x,y in [(4,5),(-2,15),(10,-2),(0,200)]:
        try:c=f.bootstrap_par([x/100,y/100]);v=[c.df(1),c.df(2),100*c.zero(2),f.pv([(1,y),(2,100+y)],c)]
        except ValueError:v=[None]*4
        add('bootstrap',x,y,v)
    for x,y in [(3,4),(-2,10),(10,-2),(0,0)]:
        v=f.forward(f.Curve([1,2],[x/100,y/100]),1,2);add('forward',x,y,[x,y,100*v['simple'],100*v['continuous']])
    for x,y in [(5,5),(-5,20),(0,1),(15,20)]:
        v=f.yield_risk(100,.04,y,x/100);add('duration',x,y,[v['price'],v['macaulay'],v['modified'],v['convexity'],v['dv01']])
    for x,y in [(-100,100),(100,-100),(0,0),(100,100)]:
        flows=f.bond_flows(100,.04,5);s=[x,x/2,0,y/2,y];p=f.pv(flows,C);n=f.pv(flows,C.bump([v/10000 for v in s]));linear=-sum(v*b for v,b in zip(f.key_dv01(flows,C),s));add('keyrate',x,y,[p,n,n-p,linear,n-p-linear])
    for x,y in [(2,60),(0,100),(20,100),(20,0)]:add('loss',x,y,[f.expected_loss(100,x/100,y/100),x,y])
    for x,y in [(3,40),(0,100),(10,0),(10,100)]:
        v=f.credit_zero(100,f.Curve([5],[.03]),5,x/100,y/100);add('credit',x,y,[100*v['survival'],v['price'],100*v['expected_loss_fraction']])
    for x,y in [(2,95),(0,50),(50,110),(50,50)]:
        r=f.repo(100,x/100,.04,30);add('repo',x,y,[r['loan'],r['initial_equity'],100/r['initial_equity'] if r['initial_equity']>0 else None,max(0,r['loan']-(1-x/100)*y),r['interest']])
    for x,y in [(3,3.2),(-2,10),(10,-2),(0,0)]:
        r=f.overnight([x/100,y/100],[1,3]);a=100*r['annualized'];avg=(x+3*y)/4;add('overnight',x,y,[r['factor'],a,avg,(a-avg)*100])
    for x,y in [(120,100),(60,120),(140,80),(100,100)]:add('exercise',x,y,[min(x,y),max(x,100),x])
    for x,y in [(3,0),(0,-100),(10,100),(3,-100)]:
        r=f.swap(C.bump(y/10000),5,x/100);add('swap',x,y,[100*r['par_rate'],r['fixed_pv'],r['floating_pv'],r['receive_fixed']])
    for x,y in [(5,4),(-2,10),(15,0),(0,0)]:add('fra',x,y,[100*(x/100-y/100)*.5,f.fra_settlement(100,x/100,y/100,.5),x-y])
    for x,y in [(1500,75),(-500,100),(1500,0),(0,100)]:
        q=f.hedge_units(x,y);add('hedge',x,y,[q,x+q*y if q is not None else None])
    for x,y in [(3,100),(.5,250),(6,50),(5,250)]:
        v5=y*(x-1)/4;v1=y-v5;add('matching',x,y,[v1,v5,v1/C.df(1),v5/C.df(5)] if 1<=x<=5 else [None]*4)
    for x,y in [(101,1000),(100,100),(103,10000),(100,10000)]:
        buy=y*x/100;sell=y*.99;add('execution',x,y,[buy,buy+buy*.001,sell-sell*.001,buy+buy*.001-sell+sell*.001])
    for x,y in [(100,5),(-300,20),(300,1),(0,20)]:
        c=f.Curve([y],[.03]);flows=f.bond_flows(100,.04,y);r=f.curve_risk(flows,c);exact=f.pv(flows,c.bump(x/10000))-r['price'];linear=-r['dollar_duration']*x/10000;second=linear+.5*r['dollar_convexity']*(x/10000)**2;add('approx',x,y,[r['price'],exact,linear,second,exact-second])
    for x,y in [(20,50),(0,150),(100,0),(100,100)]:add('policy',x,y,[min(x,y),max(0,y-x),max(0,x-y)])
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',required=True,type=Path);a=p.parse_args();v=vectors();a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(v,allow_nan=False,indent=2)+'\n',encoding='utf-8');print(len(v),'fixed-income browser reference vectors')
