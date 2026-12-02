"""Small transparent financial models. Synthetic assumptions, no account/API access.

Money is in a single currency; rates are decimals, periods are explicit.
Floating point is for education, not a bank's contractual rounding engine.
"""
import math

def number(x, low=None, high=None):
    if isinstance(x, bool) or not isinstance(x, (float, int)) or not math.isfinite(x):
        raise ValueError('finite number required')
    if low is not None and x < low or high is not None and x > high:
        raise ValueError('number outside declared range')
    return float(x)

def count(n, low=1, high=1200):
    if isinstance(n, bool) or not isinstance(n, int) or not low <= n <= high:
        raise ValueError('integer period count required')
    return n

def rate(r):
    r=number(r)
    if r <= -1: raise ValueError('rate must exceed -1')
    return r

def net_worth(assets, liabilities):
    return sum(number(v,0) for v in assets)-sum(number(v,0) for v in liabilities)

def budget(income, essential, discretionary, debt, saving):
    values=[number(v,0) for v in (income,essential,discretionary,debt,saving)]
    i,e,d,b,s=values
    return {'unassigned':i-e-d-b-s,'before_saving':i-e-d-b,'saving_rate':s/i if i else None}

def compound(initial, contribution, r, n, due=False):
    p=number(initial,0);c=number(contribution,0);r=rate(r);n=count(n,0)
    if not isinstance(due,bool):raise ValueError('due must be boolean')
    rows=[{'period':0,'balance':p,'paid':p,'growth':0.0}];paid=p
    for t in range(1,n+1):
        p=(p+c)*(1+r) if due else p*(1+r)+c;paid+=c
        rows.append({'period':t,'balance':p,'paid':paid,'growth':p-paid})
    return rows

def annuity_pv(payment, r, n):
    s=number(payment,0);r=rate(r);n=count(n,0)
    return sum(s/(1+r)**t for t in range(1,n+1))

def goal_contribution(goal, initial, r, n):
    g=number(goal,0);p=number(initial,0);r=rate(r);n=count(n)
    factor=sum((1+r)**t for t in range(n))
    return max(0.0,(g-p*(1+r)**n)/factor)

def real_rate(nominal, inflation):
    return (1+rate(nominal))/(1+rate(inflation))-1

def effective_rate(nominal, periods):
    count(periods,1,366);r=number(nominal,0)
    return (1+r/periods)**periods-1

def payment(principal, monthly_rate, months):
    p=number(principal,0);r=number(monthly_rate,0);n=count(months)
    return p/n if r==0 else p*r/(-math.expm1(-n*math.log1p(r)))

def loan(principal, annual_nominal, months, extra=0):
    balance=number(principal,0);r=number(annual_nominal,0)/12;n=count(months);extra=number(extra,0)
    regular=payment(balance,r,n);rows=[]
    for t in range(1,n+1):
        if balance<=1e-9:break
        interest=balance*r;pay=min(regular+extra,balance+interest);repaid=pay-interest
        balance=max(0.0,balance-repaid)
        rows.append({'month':t,'payment':pay,'interest':interest,'principal':repaid,'balance':balance})
    return {'regular':regular,'months':len(rows),'interest':sum(v['interest'] for v in rows),'rows':rows}

def borrowing_cost(net_received, payments):
    """Unique nonnegative monthly cash-flow IRR for one receipt and repayments.

    Annual outputs are 12*i and (1+i)^12-1. Neither asserts regulatory APR.
    """
    net=number(net_received,0);p=[number(v,0) for v in payments]
    if net<=0 or not p or sum(p)<net:raise ValueError('nonnegative conventional borrowing cash flow required')
    if sum(p)==net:r=0.0
    else:
        f=lambda r:sum(v/(1+r)**(i+1) for i,v in enumerate(p))-net
        lo,hi=0.0,1.0
        while f(hi)>0 and hi<1e6:hi*=2
        if f(hi)>0:raise ValueError('root not bracketed')
        for _ in range(140):
            mid=(lo+hi)/2
            if f(mid)>0:lo=mid
            else:hi=mid
        r=(lo+hi)/2
    return {'monthly':r,'nominal_annual':12*r,'effective_annual':(1+r)**12-1}

def runway(cash, essential, reliable_income=0, shock=0):
    cash=number(cash,0);expense=number(essential,0);income=number(reliable_income,0);shock=number(shock,0)
    remaining=cash-shock;gap=max(0.0,expense-income)
    return {'remaining':remaining,'monthly_gap':gap,'months':max(0.0,remaining)/gap if gap else None,'initial_shortfall':max(0.0,-remaining)}

def deposit_cover(groups, limit=3000000):
    limit=number(limit,0);out=[]
    for institution,balances in sorted(groups.items()):
        total=sum(number(v,0) for v in balances)
        out.append({'institution':institution,'eligible':total,'covered':min(total,limit),'above_limit':max(0.0,total-limit)})
    return out

BRACKETS=(610000,1380000,2770000,5190000)
RATES=(.05,.12,.20,.30,.40)
def tax_net(taxable_net, income_year=2026):
    """Taiwan 115/116 announced net-income brackets only, not a tax filing engine."""
    count(income_year,2026,2027)
    value=number(taxable_net,0);total=0.0;lower=0.0;rows=[]
    for upper,r in zip((*BRACKETS,float('inf')),RATES):
        base=max(0.0,min(value,upper)-lower);part=base*r
        rows.append({'lower':lower,'taxed':base,'rate':r,'tax':part});total+=part;lower=upper
    marginal=next(r for upper,r in zip((*BRACKETS,float('inf')),RATES) if value<=upper)
    return {'tax':total,'average':total/value if value else None,'marginal':marginal,'rows':rows,'income_year':income_year,'filing_year':income_year+1}

def total_return(start, end, distribution=0, costs=0):
    p=number(start,0);q=number(end,0);d=number(distribution,0);c=number(costs,0)
    if p==0:raise ValueError('positive beginning value required')
    return (q+d-c-p)/p

def two_asset(weight, sigma_a, sigma_b, correlation):
    w=number(weight,0,1);a=number(sigma_a,0);b=number(sigma_b,0);rho=number(correlation,-1,1)
    return math.sqrt(max(0.0,w*w*a*a+(1-w)**2*b*b+2*w*(1-w)*rho*a*b))

def rebalance(holdings, targets, contribution=0):
    h=[number(v,0) for v in holdings];w=[number(v,0,1) for v in targets];c=number(contribution,0)
    if len(h)!=len(w) or not h or abs(sum(w)-1)>1e-9:raise ValueError('matching weights that sum to one required')
    total=sum(h)+c;trades=[total*b-a for a,b in zip(h,w)]
    return {'total':total,'trades':trades,'sale_needed':sum(-v for v in trades if v<0)}

def insurance_gap(annual_support, years, discount, debt, one_off, resources):
    return max(0.0,annuity_pv(annual_support,discount,count(years,0,80))+number(debt,0)+number(one_off,0)-number(resources,0))

def retirement(initial, returns, withdrawal, inflation=0):
    balance=number(initial,0);w=number(withdrawal,0);inflation=rate(inflation);rows=[]
    if not returns:raise ValueError('return path required')
    for t,r in enumerate(returns,1):
        r=rate(r);required=w*(1+inflation)**(t-1);paid=min(balance,required);unmet=required-paid
        balance=(balance-paid)*(1+r)
        rows.append({'year':t,'required':required,'withdrawn':paid,'unmet':unmet,'return':r,'balance':balance})
    return rows

def housing(price, down_fraction, annual_nominal, years, rent_monthly, price_growth, investment_return, maintenance=.01, buy_cost=.02, sell_cost=.04, loan_years=30):
    """Same starting cash + same annual housing budget. End-of-year flows.

    Simplified annual amortization; named input rates are assumptions, not Taiwan tax rates.
    Renter invests initial down payment/acquisition costs; whichever party spends less
    invests the difference. Sale wealth nets remaining debt and specified exit costs.
    """
    p=number(price,0);d=number(down_fraction,0,1);r=number(annual_nominal,0);n=count(years,1,40);term=count(loan_years,1,40)
    if n>term:raise ValueError('horizon must not exceed loan term')
    rent=number(rent_monthly,0)*12;g=rate(price_growth);iv=rate(investment_return)
    m=number(maintenance,0);bc=number(buy_cost,0);sc=number(sell_cost,0,1)
    balance=p*(1-d);annual_pay=payment(balance,r,term);owner_cash=0.0;renter_cash=p*(d+bc);home=p;rows=[]
    for t in range(1,n+1):
        owner_cost=annual_pay+home*m;shared=max(owner_cost,rent)
        owner_cash=owner_cash*(1+iv)+shared-owner_cost;renter_cash=renter_cash*(1+iv)+shared-rent
        interest=balance*r;principal=min(balance,max(0.0,annual_pay-interest));balance=max(0.0,balance-principal);home*=1+g
        rows.append({'year':t,'home':home,'debt':balance,'owner_cash':owner_cash,'renter_cash':renter_cash,'shared_budget':shared,'owner_wealth':owner_cash+home*(1-sc)-balance,'renter_wealth':renter_cash})
    return rows

def stress_cash(initial, income, essential, discretionary, debt, months=12, lost_months=0, shock=0, shock_month=1, inflation=0):
    balance=number(initial,0);i=number(income,0);e=number(essential,0);d=number(discretionary,0);b=number(debt,0);n=count(months,1,120)
    count(lost_months,0,n);count(shock_month,1,n);shock=number(shock,0);inflation=rate(inflation);rows=[]
    for t in range(1,n+1):
        received=0.0 if t<=lost_months else i;out=e*(1+inflation)**((t-1)/12)+d+b+(shock if t==shock_month else 0)
        opening=balance;balance+=received-out
        rows.append({'month':t,'opening':opening,'income':received,'outflow':out,'closing':balance,'unfunded':max(0.0,-balance)})
    return rows
