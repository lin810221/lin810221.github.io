"""Independent Python references for local corporate-finance laboratories."""
from pathlib import Path
import argparse,json,sys
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'corporate-finance/examples'))
import corporate_core as f
def vectors():
    out=[]
    def add(id,x,y,v):out.append(dict(id=id,x=x,y=y,values=v))
    for x,y in [(1000,300),(0,1500),(1500,0),(500,800)]:
        b=f.equity_bridge(x,100,y,100);add('bridge',x,y,[x,b['equity_raw'],b['per_share'],b['claim_gap']])
    for x,y in [(5,10),(-5,30),(0,1),(20,30)]:add('time',x,y,[100*(1+x/100)**y,100/(1+x/100)**y,10*f.annuity_factor(x/100,y)])
    for x,y in [(100,70),(10,150),(-50,0),(250,150)]:
        op=f.operating_tax(x,.2);actual=f.operating_tax(x-20,.2);free=f.fcff(x,40,y,20,.2);ni=x-20-actual;add('fcf',x,y,[x-op,free,op-actual,f.fcfe(ni,40,y,20,10)])
    for x,y in [(60,10),(0,30),(120,0),(5,30)]:
        ir=f.irr([-100,x,x]);add('npv',x,y,[f.npv([-100,x,x],y/100),100*ir if ir is not None else None,f.profitability_index(100,[x,x],y/100)])
    for x,y in [(20,40),(-50,80),(100,0),(0,0)]:add('incremental',x,y,[80,y,-60,x,f.fcff(100,y,60,x,.2)])
    for x,y in [(10,100),(0,300),(6,0),(20,0)]:add('break',x,y,[f.break_even(y,x,6),100*(x-6)-y,f.operating_leverage(100*x,600,y)])
    for x,y in [(1.2,5),(-.5,10),(2,0),(0,10)]:add('capm',x,y,[100*f.capm(.02,x,y/100),f.unlever_beta(x,.5,.2)])
    for x,y in [(40,20),(0,0),(80,40),(80,0)]:add('wacc',x,y,[100*f.wacc(.1,.05,x/100,y/100),100-x,x])
    for x,y in [(200,10),(0,1),(500,1),(500,20)]:
        v=f.issue_shares(100,x,y,.03);add('issue',x,y,[v['issued'],v['total'],100*v['original_fraction'],v['net_cash']])
    for x,y in [(200,10),(0,100),(500,0),(0,0)]:add('apv',x,y,[f.tax_shield_perpetuity(x,.2),900+f.tax_shield_perpetuity(x,.2)-y])
    for x,y in [(90,9),(400,5),(0,15),(400,15)]:
        shares=100-x/y;add('buyback',x,y,[x/y,900-x,(900-x)/shares,90/shares])
    for x,y in [(-5,10),(-100,50),(100,0),(0,0)]:add('cash',x,y,[x,max(0,y-x),max(x,y)])
    for x,y in [(40,15),(0,1),(100,25),(100,1)]:add('reinvest',x,y,[y,x*y/100,120*x/100,120*(1-x/100)])
    for x,y in [(9,3),(2,8),(8,8),(15,0)]:
        try:t=f.terminal(1000,.15,.2,y/100,.15,x/100);v=[t['next_nopat'],t['reinvestment'],t['next_fcff'],t['terminal_value']]
        except ValueError:v=[None]*4
        add('terminal',x,y,v)
    for x,y in [(10,200),(2,2500),(20,0),(2,200)]:
        b=f.equity_bridge(x*100,0,y,100);add('multiple',x,y,[x*100,b['equity_raw'],b['per_share'],b['claim_gap']])
    for x,y in [(12,9),(0,15),(25,2),(9,9)]:add('ep',x,y,[x,y,f.economic_profit(x*10,1000,y/100)])
    for x,y in [(640,60),(900,-100),(500,200),(650,60)]:add('synergy',x,y,[600+y-x-10,600+y-10])
    for x,y in [(2000,9),(4000,2),(500,3),(4000,15)]:
        try:v=100*f.reverse_margin(x,1000,.2,.03,.15,y/100)
        except ValueError:v=None
        add('reverse',x,y,[x,v])
    for x,y in [(500,800),(0,1500),(1000,0),(500,500)]:
        b=f.equity_bridge(x,0,y,100);add('claims',x,y,[b['equity_raw'],b['per_share'],b['claim_gap']])
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',required=True,type=Path);a=p.parse_args();v=vectors();a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(v,allow_nan=False,indent=2)+'\n',encoding='utf-8');print(len(v),'corporate-finance browser reference vectors')
