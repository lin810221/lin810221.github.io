"""Cross-language references using the independently executed ledger functions."""
from pathlib import Path
import argparse,json,sys
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'accounting/examples'))
import accounting_core as a
def vectors():
    out=[]
    def add(id,x,y,v):out.append(dict(id=id,x=x,y=y,values=v))
    for x in [0,400,1000]:
        for y in [0,600,1000]:add('equation',x,y,[x+y,y,x])
    for y in range(3):add('journal',100,y,[[100,0,0],[100,0,100],[0,100,100]][y])
    for n in [0,6,12]:add('prepaid',120000,n,[120000,10000*n,120000-10000*n])
    for x,y in [(600,300),(0,0),(100,0)]:add('liquidity',x,y,[a.ratio(x,y),x-y])
    for x,y in [(1000,600),(0,0),(100,300)]:add('margin',x,y,[x-y,x-y-100,None if not x else 100*(x-y)/x])
    for x,y in [(175000,100000),(-100000,-100000)]:
        opening={k:0 for k in ['net_ar','inventory','prepaid','ap','contract','wages','interest','tax']};closing={**opening,'net_ar':y};add('cash',x,y,[x,48000,y,a.cfo_bridge(x,48000,opening,closing)['cfo']])
    for x,y in [(1000,67),(2000,0),(0,100)]:add('allocation',x,y,[*a.revenue_allocation(x,[y,100-y]),x])
    for x,y in [(150000,2),(0,0),(300000,10)]:
        z=a.allowance_adjustment(x,y/100,3000);add('allowance',x,y,[z['target'],3000,z['adjustment']])
    for x in [0,100,120,200]:
        for y in [0,14,30]:
            f=a.inventory([(100,10),(100,y)],x);w=a.inventory([(100,10),(100,y)],x,'average');add('inventory',x,y,[f['cogs'],w['cogs'],f['ending'],w['ending']])
    for x,y in [(0,5),(240000,1),(12000,10)]:
        dep=a.straight_line(240000,x,y);add('depreciation',x,y,[240000-x,dep,240000-dep])
    for x,y in [(100,0),(100,5),(0,20),(1000,20)]:
        pv=a.lease_pv(x,y/100,3);add('lease',x,y,[3*x,pv,3*x-pv])
    for x,y in [(300,150),(-100,100),(0,0)]:add('eps',x,y,[x,y,a.ratio(x,y)])
    for x,y in [(150,40),(100,100),(300,0)]:
        z=a.consolidated_inventory(x,100,y/100);add('elimination',x,y,[x*y/100,z['unrealized_profit'],z['group_inventory']])
    for x,y in [(60000,3),(0,1),(120000,10)]:add('estimate',x,y,[x,y,a.straight_line(x,0,y)])
    for x,y in [(800,1000),(0,100),(-100,50),(100,-100)]:add('growth',x,y,[y-x,None if x<=0 else 100*(y-x)/x])
    for x,y in [(10,2),(-20,5),(40,1)]:
        z=a.dupont(1000*x/100,1000,2000,2000/y);add('dupont',x,y,[z['margin']*100,z['turnover'],z['leverage'],z['roe']*100])
    for x,y in [(100000,5),(0,0),(300000,10)]:add('sensitivity',x,y,[x*.02,x*y/100,x*(.02-y/100)])
    for x,y in [(900,550),(0,0),(100,200)]:add('quarter',x,y,[x,y,x-y])
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);args=p.parse_args();v=vectors();args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(v,allow_nan=False,indent=2)+'\n',encoding='utf-8');print(len(v),'accounting browser fixtures')
