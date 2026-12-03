"""Exact-cent ledger and explicit teaching calculations; no filings or account access."""
from decimal import Decimal,ROUND_HALF_UP
import math

def cents(x):
    if isinstance(x,bool):raise ValueError('money required')
    try:d=Decimal(str(x))
    except Exception as e:raise ValueError('money required') from e
    if not d.is_finite() or d<0 or d*100!=(d*100).to_integral_value():raise ValueError('nonnegative exact cents required')
    return int(d*100)
def amount(n):return n/100
def num(x,low=None):
    if isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) or low is not None and x<low:raise ValueError('finite number in range required')
    return float(x)
def ratio(n,d):
    num(n);num(d)
    return n/d if d>0 else None

# Signed debit balances are stored, including credit-normal contra assets.
ACCOUNTS={
'Cash':('asset','debit'),'AR':('asset','debit'),'Allowance':('asset','credit'),'Inventory':('asset','debit'),'Prepaid':('asset','debit'),'PPE':('asset','debit'),'AccumDep':('asset','credit'),
'AP':('liability','credit'),'WagesPay':('liability','credit'),'InterestPay':('liability','credit'),'TaxPay':('liability','credit'),'ContractLiability':('liability','credit'),'Loan':('liability','credit'),
'Capital':('equity','credit'),'Retained':('equity','credit'),'Dividends':('equity','debit'),
'Sales':('revenue','credit'),'ServiceRevenue':('revenue','credit'),'COGS':('expense','debit'),'WageExpense':('expense','debit'),'RentExpense':('expense','debit'),'DepExpense':('expense','debit'),'BadDebtExpense':('expense','debit'),'InterestExpense':('expense','debit'),'TaxExpense':('expense','debit')}
class Ledger:
    def __init__(self):self.balances={k:0 for k in ACCOUNTS};self.entries=[];self.ids=set()
    def post(self,ident,period,memo,lines,cash_class=None):
        if not ident or ident in self.ids or not isinstance(period,int) or isinstance(period,bool) or period<1:raise ValueError('unique id and positive period required')
        if cash_class not in (None,'O','I','F'):raise ValueError('cash classification required')
        checked=[];dr=cr=0
        for account,debit,credit in lines:
            if account not in ACCOUNTS:raise ValueError('unknown account')
            d,c=cents(debit),cents(credit)
            if (d>0)==(c>0):raise ValueError('exactly one positive side per line')
            checked.append((account,d,c));dr+=d;cr+=c
        if not checked or dr!=cr:raise ValueError('entry debits must equal credits')
        cash=sum(d-c for a,d,c in checked if a=='Cash')
        if cash and cash_class is None or not cash and cash_class is not None:raise ValueError('cash-only classification mismatch')
        # Validate all lines before mutating; a failed entry cannot partially post.
        for a,d,c in checked:self.balances[a]+=d-c
        self.ids.add(ident);self.entries.append({'id':ident,'period':period,'memo':memo,'lines':checked,'cash_class':cash_class,'cash_cents':cash})
    def balance(self,a):return self.balances[a]
    def trial(self):return [{'account':a,'debit':amount(max(v,0)),'credit':amount(max(-v,0))} for a,v in self.balances.items()]
    def statements(self):
        by=lambda group:sum(v for a,v in self.balances.items() if ACCOUNTS[a][0]==group)
        revenue=-by('revenue');expense=by('expense');ni=revenue-expense
        assets=by('asset');liabilities=-by('liability');equity=-by('equity')+ni
        return {'assets':amount(assets),'liabilities':amount(liabilities),'equity':amount(equity),'revenue':amount(revenue),'expenses':amount(expense),'net_income':amount(ni),'balance_residual':amount(assets-liabilities-equity),'cash':amount(self.balance('Cash'))}
    def cashflows(self,period):
        out={k:0 for k in ['O','I','F']}
        for e in self.entries:
            if e['period']==period and e['cash_class']:out[e['cash_class']]+=e['cash_cents']
        return {k:amount(v) for k,v in out.items()}
    def close(self,period):
        lines=[]
        for a,v in self.balances.items():
            if (ACCOUNTS[a][0] in ('revenue','expense') or a=='Dividends') and v:
                lines.append((a,amount(max(-v,0)),amount(max(v,0))))
        residual=sum(cents(d)-cents(c) for a,d,c in lines)
        if residual:lines.append(('Retained',amount(max(-residual,0)),amount(max(residual,0))))
        if lines:self.post(f'close-{period}',period,'Close temporary accounts to retained earnings',lines)

def revenue_allocation(price,standalone):
    num(price,0);values=[num(v,0) for v in standalone];total=sum(values)
    if not values or total<=0:raise ValueError('positive standalone total required')
    return [price*v/total for v in values]
def straight_line(cost,residual,life,used=1):
    num(cost,0);num(residual,0);num(life,0);num(used,0)
    if life<=0 or residual>cost or used>life:raise ValueError('valid useful life and residual required')
    return (cost-residual)/life*used
def impairment(carrying,fair_less_cost,value_in_use):
    a,b,c=[num(v,0) for v in (carrying,fair_less_cost,value_in_use)];recover=max(b,c)
    return {'recoverable':recover,'loss':max(0,a-recover),'closing':min(a,recover)}
def allowance_adjustment(gross,loss_rate,existing_credit):
    num(gross,0);num(loss_rate,0);num(existing_credit)
    if loss_rate>1:raise ValueError('loss rate at most one')
    target=gross*loss_rate
    return {'target':target,'adjustment':target-existing_credit,'net':gross-target}
def inventory(purchases,sold,method='fifo'):
    if method not in ('fifo','average') or not isinstance(sold,int) or isinstance(sold,bool) or sold<0:raise ValueError('method and integer quantity required')
    layers=[]
    for q,p in purchases:
        if not isinstance(q,int) or isinstance(q,bool) or q<=0:raise ValueError('positive integer units required')
        layers.append((q,num(p,0)))
    available=sum(q for q,p in layers);cost=sum(q*p for q,p in layers)
    if sold>available or not available:raise ValueError('insufficient inventory')
    if method=='average':cogs=sold*cost/available
    else:
        left=sold;cogs=0
        for q,p in layers:take=min(left,q);cogs+=take*p;left-=take
    return {'units':available-sold,'cogs':cogs,'ending':cost-cogs,'available_cost':cost}
def nrv(cost,selling,completion,selling_cost):
    c,s,k,f=[num(v,0) for v in (cost,selling,completion,selling_cost)];recover=max(0,s-k-f)
    return {'nrv':recover,'carrying':min(c,recover),'write_down':max(0,c-recover)}
def amortized_debt(opening,effective,coupon):
    b,i,c=[num(v,0) for v in (opening,effective,coupon)];expense=b*i
    return {'expense':expense,'cash_coupon':c,'closing':b+expense-c}
def lease_pv(payment,rate,periods):
    num(payment,0);num(rate,0)
    if not isinstance(periods,int) or isinstance(periods,bool) or not 1<=periods<=120:raise ValueError('integer periods required')
    return sum(payment/(1+rate)**t for t in range(1,periods+1))
def cfo_bridge(ni,dep,opening,closing):
    # Net AR convention: do not add credit-loss expense a second time.
    num(ni);num(dep,0);asset=['net_ar','inventory','prepaid'];liability=['ap','contract','wages','interest','tax']
    for key in asset+liability:num(opening[key]);num(closing[key])
    adjustments={key:(closing[key]-opening[key])*(-1 if key in asset else 1) for key in asset+liability}
    return {'net_income':ni,'depreciation':dep,'adjustments':adjustments,'cfo':ni+dep+sum(adjustments.values())}
def dupont(net_income,sales,avg_assets,avg_equity):
    for v in [net_income,sales,avg_assets,avg_equity]:num(v)
    if min(sales,avg_assets,avg_equity)<=0:return {'margin':None,'turnover':None,'leverage':None,'roe':None}
    return {'margin':net_income/sales,'turnover':sales/avg_assets,'leverage':avg_assets/avg_equity,'roe':net_income/avg_equity}
def cash_cycle(avg_ar,credit_sales,avg_inventory,cogs,avg_ap,purchases,days=365):
    for v in [avg_ar,credit_sales,avg_inventory,cogs,avg_ap,purchases,days]:num(v,0)
    if not days or min(credit_sales,cogs,purchases)<=0:return {'dso':None,'dio':None,'dpo':None,'ccc':None}
    dso=avg_ar/credit_sales*days;dio=avg_inventory/cogs*days;dpo=avg_ap/purchases*days
    return {'dso':dso,'dio':dio,'dpo':dpo,'ccc':dso+dio-dpo}
def consolidated_inventory(transfer,cost,unsold_fraction):
    for v in [transfer,cost,unsold_fraction]:num(v,0)
    if transfer<cost or unsold_fraction>1:raise ValueError('nonnegative internal profit example required')
    profit=(transfer-cost)*unsold_fraction
    return {'unrealized_profit':profit,'group_inventory':transfer*unsold_fraction-profit}
