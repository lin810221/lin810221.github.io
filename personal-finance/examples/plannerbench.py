"""Reproducible hypothetical households, not empirical household or investment data."""
from pathlib import Path
import argparse,csv,hashlib,json,platform
from finance_core import *

HOUSEHOLDS=[
 dict(id='starter',income=48000,essential=28000,discretionary=6000,debt_payment=8000,cash=80000,investments=120000,home=0,liabilities=180000),
 dict(id='family',income=100000,essential=50000,discretionary=10000,debt_payment=25000,cash=300000,investments=1000000,home=10000000,liabilities=5000000),
 dict(id='pre_retirement',income=70000,essential=40000,discretionary=5000,debt_payment=0,cash=1200000,investments=6000000,home=0,liabilities=0)]
def execute(destination):
    destination=Path(destination)
    if destination.exists():raise ValueError('output must not exist; preserve earlier evidence')
    destination.mkdir(parents=True);counts={}
    def save(name,rows):
        if not rows:raise ValueError('empty evidence')
        with (destination/(name+'.csv')).open('w',encoding='utf-8',newline='') as stream:
            w=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
        counts[name]=len(rows)
    save('households',HOUSEHOLDS);cash=[];scenario_summary=[]
    for h in HOUSEHOLDS:
        for name,lost,shock in [('base',0,0),('income_loss',3,0),('combined',3,100000)]:
            rows=stress_cash(h['cash'],h['income'],h['essential'],h['discretionary'],h['debt_payment'],lost_months=lost,shock=shock,shock_month=4,inflation=.02)
            for r in rows:cash.append({'household':h['id'],'scenario':name,**r})
            scenario_summary.append({'household':h['id'],'scenario':name,'minimum_cash':min(r['closing'] for r in rows),'final_cash':rows[-1]['closing'],'first_unfunded_month':next((r['month'] for r in rows if r['closing']<0),None)})
    save('cashflow',cash);save('loan',loan(120000,.12,12)['rows']);save('compound',compound(100000,0,(1+.05)*(1-.01)-1,30))
    path=[-.2,.25]+[.03]*18;ret=[]
    for name,values in [('early_loss',path),('late_loss',list(reversed(path)))]:
        for r in retirement(1000000,values,50000,.02):ret.append({'path':name,**r})
    save('retirement',ret)
    save('tax',[{'income_year':y,'filing_year':y+1,'taxable_net':x,'bracket_tax':tax_net(x,y)['tax']} for y in [2026,2027] for x in [0,610000,610001,1000000,1380000,2770000,5190000,6000000]])
    save('allocation',[{'weight':w/10,'rho':rho,'sigma_a':.2,'sigma_b':.1,'sigma_portfolio':two_asset(w/10,.2,.1,rho)} for rho in [-1,0,1] for w in range(11)])
    hr=[]
    for g in [-.02,0,.02]:
        for r in housing(10000000,.3,.025,5,25000,g,.03):hr.append({'price_growth':g,**r})
    save('housing',hr)
    save('goals',[{'goal':120000,'initial':60000,'monthly_rate':r,'months':12,'required_monthly':goal_contribution(120000,60000,r,12)} for r in [0,.001,.003]])
    save('deposits',deposit_cover({'bank_A':[1800000,1400000],'bank_B':[500000]}))
    sources=['finance_core.py','plannerbench.py','run_calculators.py','test_finance.py','requirements.txt'];root=Path(__file__).parent
    summary={'provenance':'Original synthetic households and deterministic teaching scenarios; no empirical population, bank quotation or personalized plan.','checked':'2026-12-02','python':platform.python_version(),'currency':'TWD unless explicitly dimensionless','households':3,'scenarios':3,'months':12,'necessary_expense_annual_growth':.02,'lost_income_months':[1,2,3],'combined_shock_month':4,'combined_shock':100000,'cash_is_unfunded_plan_balance_not_automatic_credit':True,'tax_scope':'Net income brackets only: income year 2026 / filing 2027; announced 2027 / filing 2028. No eligibility, deductions, credits or AMT calculation.','housing_scope':'Annual amortization, matched initial cash and annual housing budget; assumptions are not statutory taxes.','csv_rows':counts,'scenario_results':scenario_summary,'source_sha256':{name:hashlib.sha256((root/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for name in sources}}
    (destination/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,allow_nan=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    manifest={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(destination.iterdir())};(destination/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
    return summary
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True);a=p.parse_args();s=execute(a.output);print(json.dumps(s,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
