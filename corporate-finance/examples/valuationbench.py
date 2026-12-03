"""Nine original synthetic five-year forecasts with statement and DCF checks."""
from pathlib import Path
import argparse,csv,hashlib,json,platform
from corporate_core import *
COMPANIES={
'maker':dict(revenue=1000,growth=.06,margin=.15,capex=.08,dep=.10,ar=.15,inventory=.10,ap=.08,cash=100,ppe=400,debt=200,kd=.05,cost=.09,shares=100,terminal_margin=.15,terminal_roic=.15),
'subscription':dict(revenue=1000,growth=.12,margin=.20,capex=.03,dep=.10,ar=.12,inventory=0,ap=.04,cash=60,ppe=80,debt=0,kd=.05,cost=.10,shares=100,terminal_margin=.20,terminal_roic=.20),
'expander':dict(revenue=1000,growth=.15,margin=.08,capex=.20,dep=.10,ar=.18,inventory=.15,ap=.10,cash=20,ppe=600,debt=400,kd=.06,cost=.105,shares=100,terminal_margin=.10,terminal_roic=.12)}
SCENARIOS={'base':dict(growth_delta=0,margin_delta=0,cost_delta=0),'slowdown':dict(growth_delta=-.23,margin_delta=-.06,cost_delta=.015),'improve':dict(growth_delta=.02,margin_delta=.02,cost_delta=-.005)}
def forecast(company='maker',scenario='base'):
    if company not in COMPANIES or scenario not in SCENARIOS:raise ValueError('known synthetic company and scenario required')
    c=COMPANIES[company];s=SCENARIOS[scenario];tax=.20;revenue=c['revenue'];ar=revenue*c['ar'];inv=revenue*c['inventory'];ap=revenue*c['ap'];ppe=c['ppe'];cash=c['cash'];debt=c['debt'];equity=cash+ar+inv+ppe-ap-debt;initial_capital=ar+inv-ap+ppe;capital=initial_capital;rows=[];cost=c['cost']+s['cost_delta'];margin=c['margin']+s['margin_delta'];growth=c['growth']+s['growth_delta'];eps=[]
    for year in range(1,6):
        opening_cash=cash;opening_debt=debt;opening_nwc=ar+inv-ap;opening_ppe=ppe;opening_equity=equity;opening_capital=capital;revenue*=1+growth;ebit=revenue*margin;dep=opening_ppe*c['dep'];capex=revenue*c['capex'];ar=revenue*c['ar'];inv=revenue*c['inventory'];ap=revenue*c['ap'];nwc=ar+inv-ap;delta=nwc-opening_nwc;interest=opening_debt*c['kd'];pbt=ebit-interest;actual_tax=max(0,pbt)*tax;op_tax=max(0,ebit)*tax;nopat=ebit-op_tax;ni=pbt-actual_tax;dividend=.2*max(0,ni);cfo=ni+dep-delta;cfi=-capex;raw_cash=opening_cash+cfo+cfi-dividend;borrowing=max(0,10-raw_cash);debt+=borrowing;cash=raw_cash+borrowing;ppe=opening_ppe+capex-dep;equity=opening_equity+ni-dividend;capital=nwc+ppe;free=fcff(ebit,dep,capex,delta,tax);equity_free=fcfe(ni,dep,capex,delta,borrowing);shield=op_tax-actual_tax;ep=economic_profit(nopat,opening_capital,cost);assets=cash+ar+inv+ppe;liabilities=ap+debt
        assert abs(assets-liabilities-equity)<1e-7
        assert abs(cash-(opening_cash+cfo+cfi+borrowing-dividend))<1e-7
        assert abs(free-(nopat-(capital-opening_capital)))<1e-7
        assert abs(equity_free-(free-interest+shield+borrowing))<1e-7
        rows.append(dict(year=year,revenue=revenue,ebit=ebit,depreciation=dep,ebitda=ebit+dep,interest=interest,pbt=pbt,current_tax=actual_tax,operating_tax=op_tax,nopat=nopat,net_income=ni,ar=ar,inventory=inv,ap=ap,nwc=nwc,change_nwc=delta,capex=capex,ppe=ppe,cash=cash,opening_cash=opening_cash,opening_debt=opening_debt,opening_capital=opening_capital,debt=debt,equity=equity,assets=assets,liabilities=liabilities,balance_residual=assets-liabilities-equity,cfo=cfo,cfi=cfi,new_borrowing=borrowing,dividend=dividend,cff=borrowing-dividend,fcff=free,fcfe=equity_free,actual_interest_shield=shield,invested_capital=capital,roic_beginning=nopat/opening_capital if opening_capital>0 else None,economic_profit=ep));eps.append(ep)
    # Stable margin and incremental ROIC are explicit terminal assumptions, not extrapolated last FCFF.
    tv=terminal(revenue,c['terminal_margin'],tax,.025,c['terminal_roic'],cost);value=dcf([r['fcff'] for r in rows],cost,tv['terminal_value']);bridge=equity_bridge(value['enterprise'],c['cash'],c['debt'],c['shares']);ep_value=initial_capital+sum(e/(1+cost)**t for t,e in enumerate(eps,1))+(tv['terminal_value']-capital)/(1+cost)**5
    assert abs(value['enterprise']-ep_value)<1e-7
    summary=dict(company=company,scenario=scenario,cost=cost,forecast_growth=growth,forecast_margin=margin,terminal_growth=.025,terminal_margin=c['terminal_margin'],terminal_roic=c['terminal_roic'],initial_capital=initial_capital,initial_cash=c['cash'],initial_debt=c['debt'],shares=c['shares'],pv_explicit=sum(value['pv_flows']),pv_terminal=value['pv_terminal'],terminal_share=value['terminal_share'],enterprise=value['enterprise'],economic_profit_value=ep_value,**bridge,final_cash=cash,final_debt=debt,total_new_borrowing=sum(r['new_borrowing'] for r in rows))
    return {'rows':rows,'summary':summary,'terminal':tv}
def execute(destination):
    p=Path(destination)
    if p.exists():raise ValueError('output directory must not exist')
    p.mkdir(parents=True);forecasts=[];results=[];terminals=[]
    for company in COMPANIES:
        for scenario in SCENARIOS:
            run=forecast(company,scenario);forecasts.extend(dict(company=company,scenario=scenario,**r) for r in run['rows']);results.append(run['summary']);terminals.append(dict(company=company,scenario=scenario,**run['terminal']))
    counts={}
    def save(name,rows):
        with (p/(name+'.csv')).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
        counts[name]=len(rows)
    save('forecast',forecasts);save('valuation',results);save('terminal',terminals)
    base=forecast();flows=[r['fcff'] for r in base['rows']];last=base['rows'][-1]['revenue'];sensitivity=[]
    for cost in [.07,.08,.09,.10,.11]:
        for g in [0,.01,.02,.03,.04]:
            t=terminal(last,.15,.2,g,.15,cost);v=dcf(flows,cost,t['terminal_value']);sensitivity.append(dict(cost=cost,growth=g,enterprise=v['enterprise']))
    save('sensitivity',sensitivity)
    save('project',[dict(year=t,cash=c,discounted=c/1.10**t) for t,c in enumerate([-100,60,60])])
    save('wacc',[dict(debt_weight=d/10,ke=.10,kd=.05,tax=.2,wacc=wacc(.10,.05,d/10,.2)) for d in range(9)])
    save('beta',[dict(debt_equity=d/4,unlevered=.8,tax=.2,relevered=relever_beta(.8,d/4,.2)) for d in range(9)])
    save('reverse',[dict(enterprise_target=v,required_terminal_margin=reverse_margin(v,1000,.2,.025,.15,.09)) for v in [1000,1500,2000,2500,3000]])
    save('multiples',[dict(name=n,metric=m,multiple=x,enterprise=multiple_value(m,x)) for n,m,x in [('peer_low',100,8),('peer_mid',100,10),('peer_high',100,12)]])
    save('checks',[dict(company=r['company'],scenario=r['scenario'],year=r['year'],balance=r['balance_residual'],cash_residual=r['cash']-r['opening_cash']-r['cfo']-r['cfi']-r['cff'],fcff_capital_residual=r['fcff']-r['nopat']+r['invested_capital']-r['opening_capital'],fcfe_residual=r['fcfe']-r['fcff']+r['interest']-r['actual_interest_shield']-r['new_borrowing']) for r in forecasts])
    root=Path(__file__).parent;sources=['corporate_core.py','valuationbench.py','run_examples.py','test_corporate.py','requirements.txt'];summary=dict(checked='2026-12-03',python=platform.python_version(),provenance='Original synthetic corporate forecasts, not real entities, market quotations or formal valuation opinions.',companies=3,scenarios=3,years=5,results=results,csv_rows=counts,policy='Year-end operating flows; interest on opening debt, 20% illustrative current tax floored at zero, no loss carryforward or deferred tax. Dividend 20% positive NI. Explicit unlimited hypothetical new borrowing at year end preserves minimum cash 10; never a verified credit facility.',valuation_scope='FCFF discounted at assumed target-market WACC; financing forecast does not establish those market weights. Terminal next NOPAT requires growth/ROIC reinvestment. Initial cash wholly nonoperating and opening debt assumed market value for bridge; no other claims in integrated case.',limitations='No actual tax filing, binding finance, IFRS fair-value certification, general M&A or LBO engine. Negative raw equity is preserved and per-share left undefined. FCFE cash bridge is verified; constant-Ke equity DCF equivalence is not asserted under changing debt.',source_sha256={n:hashlib.sha256((root/n).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for n in sources})
    (p/'summary.json').write_text(json.dumps(summary,allow_nan=False,indent=2)+'\n',encoding='utf-8',newline='\n');manifest={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(p.iterdir())};(p/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n');return summary
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);a=p.parse_args();print(json.dumps(execute(a.output),indent=2))
