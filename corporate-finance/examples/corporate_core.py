"""Original corporate-finance teaching calculations. No legal tax or market feed."""
import math
def num(x,lo=None,hi=None):
    if isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) or lo is not None and x<lo or hi is not None and x>hi:raise ValueError('finite number within stated range required')
    return x
def periods(n):
    if isinstance(n,bool) or not isinstance(n,int) or not 1<=n<=120:raise ValueError('integer periods 1..120 required')
    return n
def discount_rate(r):
    num(r)
    if r<=-1:raise ValueError('rate must exceed minus one')
    return r
def npv(flows,r):
    discount_rate(r);v=[num(x) for x in flows]
    if not v or len(v)>121:raise ValueError('cash flows at time zero through 120 required')
    return sum(x/(1+r)**t for t,x in enumerate(v))
def irr(flows):
    v=[num(x) for x in flows];sg=[1 if x>0 else -1 for x in v if x]
    if not 2<=len(v)<=121 or v[0]>=0 or sum(a!=b for a,b in zip(sg,sg[1:]))!=1:return None
    lo=-.9;hi=1.
    while npv(v,hi)>0 and hi<1e6:hi=hi*2+1
    if npv(v,lo)*npv(v,hi)>0:return None
    for _ in range(120):
        mid=(lo+hi)/2
        if npv(v,mid)>0:lo=mid
        else:hi=mid
    return (lo+hi)/2
def mirr(flows,finance,reinvest):
    v=[num(x) for x in flows];discount_rate(finance);discount_rate(reinvest)
    if not 2<=len(v)<=121:raise ValueError('at least one future period required')
    n=len(v)-1;pv=-sum(x/(1+finance)**t for t,x in enumerate(v) if x<0);fv=sum(x*(1+reinvest)**(n-t) for t,x in enumerate(v) if x>0)
    if pv<=0 or fv<=0:return None
    return (fv/pv)**(1/n)-1
def annuity_factor(r,n):
    discount_rate(r);periods(n);return sum(1/(1+r)**t for t in range(1,n+1))
def equivalent_annuity(value,r,n):return num(value)/annuity_factor(r,n)
def profitability_index(initial,future_flows,r):
    num(initial)
    if initial<=0:raise ValueError('positive initial investment required')
    return npv([0,*future_flows],r)/initial
def operating_tax(ebit,tax):return max(0,num(ebit))*num(tax,0,1)
def fcff(ebit,dep,capex,change_nwc,tax):return num(ebit)-operating_tax(ebit,tax)+num(dep,0)-num(capex,0)-num(change_nwc)
def fcfe(ni,dep,capex,change_nwc,net_borrowing):return num(ni)+num(dep,0)-num(capex,0)-num(change_nwc)+num(net_borrowing)
def break_even(fixed,price,unit_variable):
    num(fixed,0);num(price,0);num(unit_variable,0)
    if price<=unit_variable:return None
    return fixed/(price-unit_variable)
def operating_leverage(sales,variable,fixed):
    s=num(sales,0);v=num(variable,0);f=num(fixed,0);ebit=s-v-f
    return (s-v)/ebit if ebit>0 else None
def capm(rf,beta,erp):return num(rf)+num(beta)*num(erp)
def unlever_beta(beta,debt_equity,tax):return num(beta)/(1+(1-num(tax,0,1))*num(debt_equity,0))
def relever_beta(beta,debt_equity,tax):return num(beta)*(1+(1-num(tax,0,1))*num(debt_equity,0))
def wacc(ke,kd,debt_weight,tax):
    num(ke,0);num(kd,0);num(debt_weight,0,1);num(tax,0,1);return (1-debt_weight)*ke+debt_weight*kd*(1-tax)
def tax_shield_perpetuity(debt,tax):return num(debt,0)*num(tax,0,1)
def issue_shares(old_shares,raise_gross,price,fee):
    num(old_shares,0);num(raise_gross,0);num(price);num(fee,0,1)
    if price<=0 or old_shares<=0:raise ValueError('positive price and original shares required')
    issued=raise_gross/price;return {'issued':issued,'total':old_shares+issued,'original_fraction':old_shares/(old_shares+issued),'net_cash':raise_gross*(1-fee)}
def economic_profit(nopat,capital,cost):return num(nopat)-num(capital,0)*num(cost,0)
def perpetuity(next_cash,r,g):
    num(next_cash);discount_rate(r);num(g)
    if g<=-1 or r<=g:raise ValueError('convergent growth and discount rate required')
    return next_cash/(r-g)
def terminal(revenue,margin,tax,g,roic,cost):
    num(revenue,0);num(margin,0,1);num(tax,0,1);num(g,0);num(roic,0);num(cost,0)
    if cost<=g or roic<=g:raise ValueError('cost and terminal ROIC must exceed nonnegative growth')
    nopat=revenue*(1+g)*margin*(1-tax);reinvestment=nopat*g/roic;cash=nopat-reinvestment
    return {'next_nopat':nopat,'reinvestment':reinvestment,'next_fcff':cash,'terminal_value':cash/(cost-g)}
def dcf(flows,cost,terminal_value,midyear=False):
    discount_rate(cost);v=[num(x) for x in flows];num(terminal_value)
    if not 1<=len(v)<=120:raise ValueError('future cash flow periods required')
    pv=[c/(1+cost)**(i+1-(.5 if midyear else 0)) for i,c in enumerate(v)];tv=terminal_value/(1+cost)**len(v)
    return {'pv_flows':pv,'pv_terminal':tv,'enterprise':sum(pv)+tv,'terminal_share':tv/(sum(pv)+tv) if sum(pv)+tv>0 else None}
def equity_bridge(enterprise,cash,debt,shares,minority=0,other=0,nonoperating=0):
    num(enterprise);num(cash,0);num(debt,0);num(shares);num(minority,0);num(other,0);num(nonoperating,0)
    if shares<=0:raise ValueError('positive consistent share count required')
    raw=enterprise+cash+nonoperating-debt-minority-other
    return {'equity_raw':raw,'per_share':raw/shares if raw>=0 else None,'claim_gap':max(0,-raw)}
def multiple_value(metric,multiple):return num(metric)*num(multiple,0)
def synergy_value(combined,standalone_a,standalone_b,integration):return num(combined)-num(standalone_a)-num(standalone_b)-num(integration,0)
def scenario_value(probabilities,values):
    p=[num(v,0,1) for v in probabilities];x=[num(v) for v in values]
    if not p or len(p)!=len(x) or abs(sum(p)-1)>1e-10:raise ValueError('aligned probabilities summing to one required')
    return sum(a*b for a,b in zip(p,x))
def reverse_margin(target,revenue,tax,g,roic,cost):
    num(target,0);num(revenue);num(tax,0,1);num(g,0);num(roic,0);num(cost,0)
    if revenue<=0 or tax>=1 or cost<=g or roic<=g:raise ValueError('positive, convergent terminal-only model required')
    return target*(cost-g)/(revenue*(1+g)*(1-tax)*(1-g/roic))
