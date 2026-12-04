"""Independent Python references for local JavaScript derivative labs."""
from pathlib import Path
import argparse,json,sys
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'derivatives/examples'))
from derivative_core import *
from hedgebench import paths

def evaluate(ident,x,y):
    if ident=='payoff':return[payoff(x,y),payoff(x,y,'put')]
    if ident=='forward':return[forward(100,1,x/100,y/100),forward(100,1,x/100,y/100,100)]
    if ident=='margin':
        rows=margin_path([100,100-y,100],x)
        return[rows[-1]['wealth'],*[sum(r[k] for r in rows) for k in ('requested','paid','unmet')],rows[-1]['payable_gap']]
    if ident=='parity':
        c=bs_price(x,100,1,.03,.2,y/100);p=bs_price(x,100,1,.03,.2,y/100,'put');return[c,p,c-p-x*exp(-y/100)+100*exp(-.03)]
    if ident=='spread':
        v=payoff(x,100)-payoff(x,110);return[v,v-y*exp(.03)]
    if ident=='tree':
        try:return[binomial(100,100,1,.03,y/100,0,x),bs_price(100,100,1,.03,y/100),binomial(100,100,1,.03,y/100,0,x,'put',True),binomial(100,100,1,.03,y/100,0,x,'put')]
        except ValueError:return[None]*4
    if ident=='bsm':return[bs_price(x,100,1,.03,y/100),bs_price(x,100,1,.03,y/100,0,'put')]
    if ident in ('delta','gamma','vega'):
        g=greeks(x,100,y/12,.03,.2);return[g[k] for k in ('delta','gamma','vega','vega_pp','theta_day','rho_pp')]
    if ident=='iv':
        v=implied_vol(x,100,100,y/365,.03);return[v,None if v is None else 100*v]
    if ident=='hedge':
        v=hedge_path(paths()[list(paths())[x]],'scheduled_delta',y/100);return[v[k] for k in ('final_pnl','total_fees','total_interest','max_assumed_borrowing')]
    if ident=='swap':return[swap_value(100,x/100,[.97,.94],[1,1],[y/100,y/100])]
    if ident=='var':return list(var_es([-5,0,5,10,y],x/100).values())
    if ident=='normal':return list(normal_risk(x,y).values())
    if ident=='stress':
        g=greeks(100,100,1,.03,.2);exact=bs_price(100+x,100,1,.03,.2+y/100)-bs_price(100,100,1,.03,.2);approx=g['delta']*x+.5*g['gamma']*x*x+g['vega']*y/100;return[exact,approx,exact-approx]
    if ident=='netting':return[max(x,0)+max(-y,0),max(x-y,0)]
    if ident=='cva':return[cva([.97,.94],[10,12],[x/100,x/100],y/100)]
    if ident=='cash':return[min(x,y),max(y-x,0)]
    raise ValueError('unknown lab')

def vectors():
    cases={'payoff':[(50,100),(100,100),(150,100)],'forward':[(-2,0),(3,1),(10,8)],'margin':[(0,3),(0,40),(5,4),(20,12)],'parity':[(50,0),(100,0),(150,8)],'spread':[(70,4),(105,4),(140,10)],'tree':[(5,1),(5,20),(50,20),(200,60)],'bsm':[(50,0),(100,20),(150,80)],'delta':[(100,0),(100,12),(50,24)],'gamma':[(100,1),(60,3),(140,24)],'vega':[(100,1),(100,12),(140,24)],'iv':[(0,365),(10,365),(100,365),(10,0),(99,365)],'hedge':[(i,c) for i in range(4) for c in (0,.25,1)],'swap':[(0,10),(4,3),(8,-2)],'var':[(75,40),(80,40),(95,40),(99,100)],'normal':[(-20,0),(0,10),(20,30)],'stress':[(-40,-20),(-20,10),(0,0),(40,40)],'netting':[(10,7),(0,30),(30,0)],'cva':[(0,60),(2,60),(20,100)],'cash':[(5,12),(0,50),(30,0)]}
    return [dict(id=k,x=x,y=y,values=evaluate(k,x,y)) for k,rows in cases.items() for x,y in rows]
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',default='.qa/derivative-reference-vectors.json');a=p.parse_args();out=R/a.output;out.parent.mkdir(exist_ok=True,parents=True);v=vectors();out.write_text(json.dumps(v,indent=2,allow_nan=False)+'\n',encoding='utf-8');print(len(v),'independent Python reference vectors')
