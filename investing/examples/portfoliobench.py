"""Twelve deterministic synthetic experiments, never a historical market backtest."""
from pathlib import Path
import argparse,csv,hashlib,json,math,platform
from investment_core import *
TARGET=[.6,.3,.1]
def paths():
    equity=[.012+.014*math.sin(t*.8) for t in range(24)];bonds=[.002+.006*math.cos(t*.7) for t in range(24)];cash=[.001]*24
    early=equity.copy();early[1]=-.25;early[2]=-.10;early[3]=.14
    shock=equity.copy();sb=bonds.copy();shock[10]=-.18;sb[10]=-.12
    return {'baseline':list(zip(equity,bonds,cash)),'early_crash':list(zip(early,bonds,cash)),'late_crash':list(zip(reversed(early),reversed(bonds),cash)),'joint_shock':list(zip(shock,sb,cash))}
def simulate(rows,rule='calendar',fee=.001,annual_fee=.004,initial=1000000,contribution=10000,withdrawal=15000):
    if rule not in ('hold','calendar','threshold'):raise ValueError('unknown rule')
    number(initial,0);number(contribution,0);number(withdrawal,0);number(fee,0,.5);number(annual_fee,0,1)
    h=[initial*w for w in TARGET];ledger=[];positions=[];trades=[];period_returns=[];investor={0:-initial};total_cost=0
    for month,rs in enumerate(rows,1):
        if len(rs)!=3:raise ValueError('three synthetic assets required')
        returns(rs);opening=sum(h);requested=contribution if month<=12 else -withdrawal;flow=apply_flow(h,requested,fee);h=flow['holdings'];basis=opening+flow['actual_flow'];investor[month-1]=investor.get(month-1,0)-flow['actual_flow']
        drift=max(abs(v/sum(h)-w) for v,w in zip(h,TARGET)) if sum(h) else 0
        trigger=rule=='calendar' and month%6==0 or rule=='threshold' and drift>.05
        trade=rebalance(h,TARGET,fee) if trigger else {'holdings':h.copy(),'trades':[0,0,0],'fee':0,'gross_traded':0};h=trade['holdings']
        before_market=sum(h);market_pnl=sum(v*r for v,r in zip(h,rs));h=[v*(1+r) for v,r in zip(h,rs)];ongoing=sum(h)*(1-(1-annual_fee)**(1/12));scale=(1-annual_fee)**(1/12);h=[v*scale for v in h];closing=sum(h);net_return=closing/basis-1 if basis>0 else None
        if net_return is not None:period_returns.append(net_return)
        costs=flow['fee']+trade['fee']+ongoing;total_cost+=costs
        assert abs(closing-(opening+flow['actual_flow']-flow['fee']-trade['fee']+market_pnl-ongoing))<=max(1e-7,closing*1e-12)
        ledger.append(dict(month=month,opening=opening,requested_flow=requested,actual_flow=flow['actual_flow'],unmet=flow['unmet'],flow_fee=flow['fee'],rebalance_fee=trade['fee'],ongoing_fee=ongoing,market_pnl=market_pnl,closing=closing,net_return=net_return,rebalance=bool(trigger),pretrade_drift=drift))
        for asset,v,t in zip(['equity','bonds','cash'],h,trade['trades']):positions.append(dict(month=month,asset=asset,value=v,weight=v/closing if closing else None));trades.append(dict(month=month,asset=asset,trade=t))
    investor[len(rows)]=investor.get(len(rows),0)+sum(h);ir=irr([investor.get(t,0) for t in range(len(rows)+1)])
    result={'rule':rule,'months':len(rows),'final_wealth':sum(h),'total_fees':total_cost,'unmet':sum(v['unmet'] for v in ledger),'rebalance_events':sum(v['rebalance'] for v in ledger),'cumulative_twr':math.prod(1+r for r in period_returns)-1 if period_returns else None,'monthly_mwr':ir,'maximum_drawdown_unitized':drawdowns(period_returns)['maximum_drawdown'] if period_returns else None,'volatility_annual_iid':sample_risk(period_returns)['annual_volatility_iid'] if len(period_returns)>1 else None}
    return dict(ledger=ledger,positions=positions,trades=trades,summary=result)
def execute(destination):
    p=Path(destination)
    if p.exists():raise ValueError('output must not exist')
    p.mkdir(parents=True);counts={};runs=[];ledger=[];positions=[];trades=[];raw=[]
    for scenario,rows in paths().items():
        for month,r in enumerate(rows,1):raw.append(dict(scenario=scenario,month=month,equity=r[0],bonds=r[1],cash=r[2]))
        for rule in ['hold','calendar','threshold']:
            x=simulate(rows,rule);runs.append(dict(scenario=scenario,**x['summary']))
            for stem,dest in [('ledger',ledger),('positions',positions),('trades',trades)]:dest.extend(dict(scenario=scenario,rule=rule,**r) for r in x[stem])
    def save(name,rows):
        with (p/(name+'.csv')).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
        counts[name]=len(rows)
    for stem,data in [('returns',raw),('ledger',ledger),('holdings',positions),('trades',trades),('results',runs)]:save(stem,data)
    save('frontier',[dict(weight_equity=w/100,**two_asset(w/100,.20,.08,.1)) for w in range(101)])
    save('bonds',[dict(yield_rate=y/100,**bond(1000,.04,y/100,5)) for y in range(21)])
    samples=[[.1,-.1,.05,-.02],[-.25,.14,.05,.02],[.01,.01,.01,.01],[0,-.15,-.05,.1]]
    save('return_metrics',[dict(sample=i,geometric=geometric(r),**sample_risk(r),**historical_tail(r,.75),drawdown=drawdowns(r)['maximum_drawdown']) for i,r in enumerate(samples,1)])
    save('fx',[dict(local_return=l,currency_return=c,base_return=fx(l,c)) for l in [-.1,0,.1] for c in [-.1,0,.1]])
    save('attribution',[dict(asset=asset,wp=wp,wb=wb,rp=rp,rb=rb,allocation=(wp-wb)*(rb-.05),selection=wb*(rp-rb),interaction=(wp-wb)*(rp-rb)) for asset,wp,wb,rp,rb in [('A',.6,.5,.12,.08),('B',.4,.5,.01,.02)]])
    root=Path(__file__).parent;sources=['investment_core.py','portfoliobench.py','run_examples.py','test_investment.py','requirements.txt']
    summary=dict(checked='2026-12-03',python=platform.python_version(),provenance='Original deterministic synthetic paths, not observed returns or an out-of-sample market backtest.',scenarios=4,rules=3,periods=24,results=runs,csv_rows=counts,policy='Beginning-of-month proportional external flow including transaction costs; rule observes only pre-return holdings; then self-financed rebalance, monthly total return, then asset-wide annual fee converted multiplicatively. Fractional holdings; no borrowing; unserved withdrawal recorded.',limitations='No taxes, bid-ask microstructure, settlement, FX hedge, market impact, individual product rules or live trading. Annualized volatility assumes IID; monthly MWR is conditional on one sign change and search bracket.',source_sha256={n:hashlib.sha256((root/n).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for n in sources})
    (p/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n');manifest={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(p.iterdir())};(p/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n');return summary
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);args=p.parse_args();print(json.dumps(execute(args.output),indent=2))
