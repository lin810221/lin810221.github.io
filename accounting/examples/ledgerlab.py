"""Original two-period teaching entity, not an IFRS-complete filing or real company."""
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
import argparse,csv,hashlib,json,platform
from accounting_core import *

def working(ledger):
    b=ledger.balance
    return {k:amount(v) for k,v in {'net_ar':b('AR')+b('Allowance'),'inventory':b('Inventory'),'prepaid':b('Prepaid'),'ap':-b('AP'),'contract':-b('ContractLiability'),'wages':-b('WagesPay'),'interest':-b('InterestPay'),'tax':-b('TaxPay')}.items()}

def case(receipt1=450000,receipt2=700000):
    l=Ledger();snapshots=[];bridges=[];trials=[];cash_rows=[];opening=working(l)
    def post(ident,p,memo,debit,credit,value,kind=None):l.post(ident,p,memo,[(debit,value,0),(credit,0,value)],kind)
    def finish(p,dep):
        s=l.statements();wc=working(l);bridge=cfo_bridge(s['net_income'],dep,opening,wc);cf=l.cashflows(p)
        s.update(period=p,cfo=cf['O'],cfi=cf['I'],cff=cf['F'],cash_change=sum(cf.values()),opening_cash=0 if p==1 else snapshots[-1]['cash'])
        assert s['balance_residual']==0;assert abs(bridge['cfo']-cf['O'])<1e-7;assert abs(s['cash']-s['opening_cash']-s['cash_change'])<1e-7
        snapshots.append(s);bridges.append({'period':p,'net_income':bridge['net_income'],'depreciation':dep,**bridge['adjustments'],'cfo':bridge['cfo']})
        for r in l.trial():trials.append({'period':p,**r})
        before=l.statements();l.close(p);after=l.statements()
        for key in ['assets','liabilities','equity','cash']:assert before[key]==after[key]
        return wc
    post('p1-capital',1,'Owner cash contribution','Cash','Capital',1000000,'F')
    post('p1-loan',1,'Borrow cash','Cash','Loan',400000,'F')
    post('p1-equipment',1,'Acquire equipment','PPE','Cash',240000,'I')
    post('p1-prepaid',1,'Prepay two equal periods rent','Prepaid','Cash',120000,'O')
    post('p1-purchase',1,'Purchase inventory on credit','Inventory','AP',300000)
    post('p1-sale',1,'Goods transferred on credit','AR','Sales',600000)
    post('p1-cost',1,'Recognize cost of goods sold','COGS','Inventory',240000)
    post('p1-collect',1,'Collect customers','Cash','AR',receipt1,'O')
    post('p1-suppliers',1,'Pay suppliers','AP','Cash',200000,'O')
    post('p1-service',1,'Cash services performed','Cash','ServiceRevenue',100000,'O')
    post('p1-advance',1,'Receive advance before service','Cash','ContractLiability',60000,'O')
    post('p1-wages',1,'Pay current wages','WageExpense','Cash',120000,'O')
    post('p1-dividend',1,'Pay declared dividend','Dividends','Cash',40000,'F')
    post('p1-interest-paid',1,'Pay part of current interest','InterestExpense','Cash',15000,'O')
    post('p1-interest-accrue',1,'Accrue remaining interest','InterestExpense','InterestPay',5000)
    post('p1-rent-adjust',1,'Consume first equal rent period','RentExpense','Prepaid',60000)
    post('p1-depreciation',1,'Straight line equipment depreciation','DepExpense','AccumDep',48000)
    post('p1-advance-earned',1,'Perform part of prepaid service','ContractLiability','ServiceRevenue',20000)
    post('p1-wages-accrue',1,'Accrue unpaid wages','WageExpense','WagesPay',10000)
    target=Decimal(l.balance('AR'))*Decimal('.02')/100
    post('p1-allowance',1,'Illustrative loss allowance at 2 percent','BadDebtExpense','Allowance',target.quantize(Decimal('.01'),rounding=ROUND_HALF_UP))
    tax=(Decimal(str(l.statements()['net_income']))*Decimal('.20')).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
    post('p1-tax',1,'Illustrative current tax, not real filing','TaxExpense','TaxPay',tax)
    post('p1-tax-paid',1,'Pay tax cash','TaxPay','Cash',30000,'O')
    opening=finish(1,48000)
    post('p2-purchase',2,'Purchase inventory on credit','Inventory','AP',420000)
    post('p2-sale',2,'Goods transferred on credit','AR','Sales',840000)
    post('p2-cost',2,'Recognize goods cost','COGS','Inventory',360000)
    post('p2-collect',2,'Collect customers','Cash','AR',receipt2,'O')
    post('p2-writeoff',2,'Write off an existing receivable','Allowance','AR',4000)
    post('p2-suppliers',2,'Pay suppliers','AP','Cash',380000,'O')
    post('p2-service',2,'Cash services performed','Cash','ServiceRevenue',140000,'O')
    post('p2-advance',2,'Receive more service advance','Cash','ContractLiability',80000,'O')
    post('p2-advance-earned',2,'Perform service obligations','ContractLiability','ServiceRevenue',40000)
    l.post('p2-wages',2,'Pay prior accrual and current wages',[('WagesPay',10000,0),('WageExpense',150000,0),('Cash',0,160000)],'O')
    post('p2-wages-accrue',2,'Accrue current unpaid wages','WageExpense','WagesPay',15000)
    l.post('p2-interest',2,'Pay prior accrued and current interest',[('InterestPay',5000,0),('InterestExpense',20000,0),('Cash',0,25000)],'O')
    post('p2-rent',2,'Consume remaining prepaid rent','RentExpense','Prepaid',60000)
    post('p2-equipment',2,'Acquire additional equipment at period start','PPE','Cash',120000,'I')
    post('p2-depreciation',2,'Depreciate old and new equipment','DepExpense','AccumDep',72000)
    target=Decimal(l.balance('AR'))*Decimal('.03')/100
    existing=Decimal(-l.balance('Allowance'))/100
    post('p2-allowance',2,'Adjust to target allowance at 3 percent','BadDebtExpense','Allowance',(target-existing).quantize(Decimal('.01'),rounding=ROUND_HALF_UP))
    tax=(Decimal(str(l.statements()['net_income']))*Decimal('.20')).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
    post('p2-tax',2,'Illustrative current tax','TaxExpense','TaxPay',tax)
    post('p2-tax-paid',2,'Pay tax cash','TaxPay','Cash',50000,'O')
    post('p2-dividend',2,'Pay declared dividend','Dividends','Cash',60000,'F')
    post('p2-principal',2,'Repay principal at period end','Loan','Cash',100000,'F')
    finish(2,72000)
    journal=[]
    for e in l.entries:
        for account,d,c in e['lines']:journal.append({'entry':e['id'],'period':e['period'],'memo':e['memo'],'account':account,'debit':amount(d),'credit':amount(c),'cash_class':e['cash_class'] or ''})
        if e['cash_class']:cash_rows.append({'entry':e['id'],'period':e['period'],'category':e['cash_class'],'cash':amount(e['cash_cents'])})
    return {'statements':snapshots,'bridge':bridges,'trial':trials,'journal':journal,'cash':cash_rows,'entries':len(l.entries),'closing_balances':{k:amount(v) for k,v in l.balances.items()}}

def execute(destination):
    p=Path(destination)
    if p.exists():raise ValueError('output must not exist')
    p.mkdir(parents=True);data=case();counts={}
    def save(name,rows):
        with (p/(name+'.csv')).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
        counts[name]=len(rows)
    for name in ['statements','bridge','trial','journal','cash']:save(name,data[name])
    save('inventory',[{'method':method,**inventory([(100,10),(100,14)],120,method)} for method in ['fifo','average']])
    save('depreciation',[{'year':t,'annual_depreciation':48000 if t else 0,'closing_carrying':240000-48000*t} for t in range(6)])
    save('ratios',[{'period':2,**dupont(data['statements'][1]['net_income'],data['statements'][1]['revenue'],sum(r['assets'] for r in data['statements'])/2,sum(r['equity'] for r in data['statements'])/2)}])
    scenarios=[]
    for name,a,b in [('base',450000,700000),('slow_collections',350000,550000)]:
        for r in case(a,b)['statements']:scenarios.append({'scenario':name,**r})
    save('scenarios',scenarios)
    save('allocation',[{'obligation':i+1,'standalone':s,'allocated':v} for i,(s,v) in enumerate(zip([800,400],revenue_allocation(1000,[800,400])))])
    sources=['accounting_core.py','ledgerlab.py','run_examples.py','test_accounting.py','requirements.txt'];root=Path(__file__).parent
    summary={'checked':'2026-12-03','python':platform.python_version(),'provenance':'Original synthetic teaching ledger, periods 1 and 2 are hypothetical annual periods, not a real entity or completed IFRS filing.','currency':'TWD; journals use exact cents internally','entry_count':data['entries'],'csv_rows':counts,'statements':data['statements'],'closing_balances':data['closing_balances'],'policy':'Interest paid operating; dividends paid financing. Net-AR CFO bridge adds depreciation, not credit loss twice. No OCI, deferred tax, leases or consolidation in integrated ledger.','tax':'20 percent illustrative current-tax model, not Taiwan taxable-income computation.','standards':'IFRS18 internationally 2027; Taiwan transition 2028. No claim of complete IFRS18 conversion.','source_sha256':{name:hashlib.sha256((root/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for name in sources}}
    (p/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n');manifest={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(p.iterdir())};(p/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n');return summary
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True);a=p.parse_args();print(json.dumps(execute(a.output),indent=2))
