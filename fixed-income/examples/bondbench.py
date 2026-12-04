"""Original synthetic liability matching and instantaneous curve repricing."""
from pathlib import Path
import argparse,csv,hashlib,json,platform
from rates_core import *
CURVES={'upward':[.020,.024,.028,.031,.034],'flat':[.03]*5,'inverted':[.045,.040,.035,.030,.025]}
SHOCKS={'base':[0.]*5,'up100':[.01]*5,'down100':[-.01]*5,'twist':[-.01,-.005,0,.005,.01]}
LIABILITY=[(1,15.),(2,20.),(3,25.),(4,25.),(5,120.)]
STRATEGIES=['coupon_concentration','duration_match','cashflow_match']
def positions(curve,strategy):
    if strategy not in STRATEGIES:raise ValueError('known synthetic strategy required')
    lr=curve_risk(LIABILITY,curve);initial=lr['price']
    if strategy=='coupon_concentration':
        bond=bond_flows(100,.04,5);units=initial/pv(bond,curve);return [(t,c*units) for t,c in bond]
    if strategy=='cashflow_match':return list(LIABILITY)
    # Two zero bonds match PV and its continuous parallel-rate first derivative.
    value5=(lr['dollar_duration']-initial)/4;value1=initial-value5
    assert value1>=0 and value5>=0
    return [(1,value1/curve.df(1)),(5,value5/curve.df(5))]
def scenario(curve_name='upward',strategy='duration_match',shock='twist'):
    curve=Curve([1,2,3,4,5],CURVES[curve_name]);assets=positions(curve,strategy);risk_a=curve_risk(assets,curve);risk_l=curve_risk(LIABILITY,curve);keys_a=key_dv01(assets,curve);keys_l=key_dv01(LIABILITY,curve);shifts=SHOCKS[shock];changed=curve.bump(shifts);a=pv(assets,changed);l=pv(LIABILITY,changed);linear=-sum((x-y)*d/.0001 for x,y,d in zip(keys_a,keys_l,shifts));parallel=all(abs(d-shifts[0])<1e-14 for d in shifts)
    second=-(risk_a['dollar_duration']-risk_l['dollar_duration'])*shifts[0]+.5*(risk_a['dollar_convexity']-risk_l['dollar_convexity'])*shifts[0]**2 if parallel else None
    return dict(curve=curve_name,strategy=strategy,shock=shock,initial_assets=risk_a['price'],initial_liabilities=risk_l['price'],asset_duration=risk_a['duration'],liability_duration=risk_l['duration'],net_dv01=risk_a['dv01']-risk_l['dv01'],shocked_assets=a,shocked_liabilities=l,surplus=a-l,key_linear_surplus=linear,parallel_second_surplus=second,linear_error=a-l-linear)
def execute(destination):
    p=Path(destination)
    if p.exists():raise ValueError('new output directory required; existing evidence is never overwritten')
    p.mkdir(parents=True);counts={}
    def save(name,rows):
        with (p/(name+'.csv')).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
        counts[name]=len(rows)
    curves=[];instruments=[];cashflows=[];keyrates=[];boot=[];fwds=[];results=[];swaps=[]
    bonds=[('zero1',0,1),('zero3',0,3),('zero5',0,5),('coupon2',.03,2),('coupon5',.04,5)]
    for name,rates in CURVES.items():
        c=Curve([1,2,3,4,5],rates)
        for t,z in zip(c.times,c.rates):curves.append(dict(curve=name,year=t,zero_continuous=z,discount=c.df(t)))
        for instrument,coupon,years in bonds:
            r=curve_risk(bond_flows(100,coupon,years),c);instruments.append(dict(curve=name,instrument=instrument,coupon=coupon,years=years,**r))
        pars=[par_coupon(c,n) for n in range(1,6)];b=bootstrap_par(pars)
        for t,cp in enumerate(pars,1):
            value=pv(bond_flows(100,cp,t),b);assert abs(value-100)<1e-9;boot.append(dict(curve=name,year=t,par_coupon=cp,discount=b.df(t),source_discount=c.df(t),repriced_par=value))
            f=forward(c,t-1,t);fwds.append(dict(curve=name,start=t-1,end=t,**f))
        for fixed in [.02,.03,.04]:swaps.append(dict(curve=name,fixed=fixed,**swap(c,5,fixed)))
        for strategy in STRATEGIES:
            a=positions(c,strategy);assert abs(pv(a,c)-pv(LIABILITY,c))<1e-9
            amap=dict(a);lk=key_dv01(LIABILITY,c);ak=key_dv01(a,c)
            for t,lk0,ak0 in zip(range(1,6),lk,ak):
                cashflows.append(dict(curve=name,strategy=strategy,year=t,asset_cash=amap.get(t,0.),liability_cash=dict(LIABILITY)[t]));keyrates.append(dict(curve=name,strategy=strategy,year=t,asset_dv01=ak0,liability_dv01=lk0,net_dv01=ak0-lk0))
            for shock in SHOCKS:
                r=scenario(name,strategy,shock)
                if strategy=='cashflow_match':assert abs(r['surplus'])<1e-9
                results.append(r)
    save('curves',curves);save('instruments',instruments);save('cashflows',cashflows);save('scenarios',results);save('keyrates',keyrates);save('bootstrap',boot);save('forwards',fwds)
    save('repo',[dict(haircut=h,collateral=100,rate=.04,days=30,**repo(100,h,.04,30)) for h in [0,.02,.05,.10,.20]])
    save('swaps',swaps)
    flat=Curve([1,2,3,4,5],[.03]*5)
    save('credit',[dict(hazard=h,recovery=r,years=5,**credit_zero(100,flat,5,h,r)) for h in [.01,.03,.06] for r in [.2,.4,.6]])
    source=Path(__file__).parent;names=['rates_core.py','bondbench.py','run_examples.py','test_rates.py','requirements.txt']
    summary=dict(checked='2026-12-04',python=platform.python_version(),provenance='Original synthetic continuous-zero curves and deterministic liability cash flows; no observed market data or fitted probabilities.',curves=3,strategies=3,shocks=4,results=results,csv_rows=counts,policy='Instantaneous time-zero curve repricing, no elapsed holding period. Positive fixed nominal cash flows, annual coupon dates, log-discount interpolation from time zero, no extrapolation. All strategies match initial liability PV; duration_match also matches the analytical continuous parallel first derivative.',limitations='No default, trading cost, funding, margin, taxes, changing liabilities, business-day schedules, options or calibrated MBS/CDS engines in the integrated case. Credit table is a separate risk-neutral zero-coupon model with recovery deferred to maturity. Single-curve annual swaps are pedagogical; no actual CSA or multi-curve calibration.',source_sha256={n:hashlib.sha256((source/n).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for n in names})
    (p/'summary.json').write_text(json.dumps(summary,allow_nan=False,indent=2)+'\n',encoding='utf-8',newline='\n');manifest={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(p.iterdir())};(p/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n');return summary
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);a=p.parse_args();print(json.dumps(execute(a.output),indent=2))
