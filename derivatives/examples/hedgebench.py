"""Original deterministic scenarios, never historical returns or trading advice."""
from pathlib import Path
import argparse, csv, hashlib, json, platform
from math import exp, sin, pi
from derivative_core import *

BASE=Path(__file__).resolve().parent
POLICIES=('unhedged','static_delta','scheduled_delta')

def paths():
    return {name:[100*exp(f(i,i/12)) for i in range(13)] for name,f in {
        'rally':lambda i,t:.25*t+.03*sin(2*pi*t),
        'decline':lambda i,t:-.25*t+.03*sin(2*pi*t),
        'whipsaw':lambda i,t:.05*t+.15*sin(4*pi*t),
        'jump':lambda i,t:.03*t-.30*(i>=6)+.20*(i>=9)}.items()}

def generate(output):
    output=Path(output)
    if output.exists() and any(output.iterdir()):raise ValueError('output must be empty; preserve earlier evidence')
    output.mkdir(parents=True,exist_ok=True);data={}
    data['prices']=[dict(spot=s,volatility=v,kind=k,price=bs_price(s,100,1,.03,v,0,k)) for s in (80,90,100,110,120) for v in (.1,.2,.4) for k in ('call','put')]
    data['parity']=[dict(spot=s,call=bs_price(s,100,1,.03,.2),put=bs_price(s,100,1,.03,.2,0,'put'),residual=bs_price(s,100,1,.03,.2)-bs_price(s,100,1,.03,.2,0,'put')-s+100*exp(-.03)) for s in (80,90,100,110,120)]
    data['greeks']=[dict(spot=s,**greeks(s,100,1,.03,.2)) for s in (80,90,100,110,120)]
    data['binomial']=[dict(steps=n,kind=k,american=a,price=binomial(100,100,1,.03,.2,0,n,k,a),bsm=bs_price(100,100,1,.03,.2,0,k)) for n in (5,10,25,50,100,200) for k,a in (('call',False),('put',False),('put',True))]
    data['implied']=[dict(kind=k,source_vol=v,price=bs_price(100,100,1,.03,v,0,k),recovered_vol=implied_vol(bs_price(100,100,1,.03,v,0,k),100,100,1,.03,0,k)) for v in (.1,.2,.4) for k in ('call','put')]
    data['margin']=[dict(buffer=b,**row) for b in (0,5,20) for row in margin_path(paths()['jump'],b)]
    data['var_es']=[dict(sample=name,alpha=a,**var_es(losses,a)) for name,losses in {'mixed':[-5,0,5,10,40],'all_gains':[-10,-8,-6,-4,-2],'jump':[-2,-1,0,1,100]}.items() for a in (.75,.8,.95,.99)]
    g=greeks(100,100,1,.03,.2);base=bs_price(100,100,1,.03,.2)
    data['shocks']=[dict(spot_change=ds,vol_change=dv,exact=bs_price(100+ds,100,1,.03,.2+dv)-base,approx=g['delta']*ds+.5*g['gamma']*ds*ds+g['vega']*dv) for ds in (-20,-10,0,10,20) for dv in (-.05,0,.1)]
    data['ledger']=[];data['results']=[]
    for path,prices in paths().items():
        for policy in POLICIES:
            for fee in (0,.0025):
                case=f'{path}:{policy}:{fee:.4f}';v=hedge_path(prices,policy,fee)
                data['ledger'].extend(dict(case=case,path=path,policy=policy,fee_rate=fee,**row) for row in v.pop('ledger'))
                data['results'].append(dict(case=case,path=path,**v))
    for name,rows in data.items():
        with (output/(name+'.csv')).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    sources=('derivative_core.py','hedgebench.py','run_examples.py','test_derivatives.py','requirements.txt')
    summary=dict(course='derivatives',checked='2026-12-04',python=platform.python_version(),provenance='Original synthetic deterministic paths; no observed market data or calibrated historical probabilities.',policy='One written European call; 12 monthly observations; ex-ante policies; same initial premium; no look-ahead. Negative cash is assumed borrowing at the same continuous rate as deposits.',limitations='No dividends in hedge ledger; constant model volatility; unlimited hypothetical financing; no option margin, stock borrow, credit limits, bid-ask, impact or stochastic rates. Futures margin demo is separate, uses hypothetical IM/MM and immediate close on unfunded calls.',csv_rows={k:len(v) for k,v in data.items()},source_sha256={n:hashlib.sha256((BASE/n).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for n in sources},results=data['results'],monte_carlo=monte_carlo(100,100,1,.03,.2))
    (output/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    manifest={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(output.iterdir())}
    (output/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    return summary

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',default='reports/hedgebench');a=p.parse_args()
    print(json.dumps(generate(a.output),ensure_ascii=False,indent=2))
