"""Transparent educational derivatives models; no market data or trading services."""
from math import exp, log, sqrt, pi, erfc, isfinite
from statistics import NormalDist, mean, stdev
from random import Random


def number(x, name='input', low=None, high=None):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not isfinite(x):
        raise ValueError(name + ' must be finite numeric')
    if low is not None and x < low or high is not None and x > high:
        raise ValueError(name + ' outside supported domain')
    return float(x)


def inputs(s, k, t, r, sigma, q, kind):
    s = number(s, 'spot', 1e-8, 1e8)
    k = number(k, 'strike', 1e-8, 1e8)
    t = number(t, 'years', 0, 30)
    r = number(r, 'continuous rate', -.5, 1)
    sigma = number(sigma, 'volatility', 0, 3)
    q = number(q, 'continuous yield', -.5, 1)
    if kind not in ('call', 'put'):
        raise ValueError('kind must be call or put')
    return s, k, t, r, sigma, q


def cdf(x):
    return .5 * erfc(-x / sqrt(2))


def pdf(x):
    return exp(-x*x/2) / sqrt(2*pi)


def payoff(s, k, kind='call'):
    number(s, 'terminal spot', 0)
    number(k, 'strike', 0)
    if kind not in ('call', 'put'):
        raise ValueError('invalid kind')
    return max(s-k, 0) if kind == 'call' else max(k-s, 0)


def bs_price(s, k, t, r, sigma, q=0, kind='call'):
    s,k,t,r,sigma,q = inputs(s,k,t,r,sigma,q,kind)
    if t == 0:
        return payoff(s,k,kind)
    a,b = s*exp(-q*t), k*exp(-r*t)
    if sigma == 0:
        return max(a-b,0) if kind == 'call' else max(b-a,0)
    d1 = (log(s/k)+(r-q+.5*sigma*sigma)*t)/(sigma*sqrt(t))
    d2 = d1-sigma*sqrt(t)
    v = a*cdf(d1)-b*cdf(d2) if kind=='call' else b*cdf(-d2)-a*cdf(-d1)
    return max(v,0)


def greeks(s,k,t,r,sigma,q=0,kind='call'):
    s,k,t,r,sigma,q = inputs(s,k,t,r,sigma,q,kind)
    keys=('delta','gamma','vega','vega_pp','theta','theta_day','rho','rho_pp')
    if t==0 or sigma==0:
        return dict.fromkeys(keys)
    a,b=s*exp(-q*t),k*exp(-r*t)
    d1=(log(s/k)+(r-q+.5*sigma*sigma)*t)/(sigma*sqrt(t));d2=d1-sigma*sqrt(t)
    delta=exp(-q*t)*(cdf(d1) if kind=='call' else cdf(d1)-1)
    gamma=exp(-q*t)*pdf(d1)/(s*sigma*sqrt(t));vega=a*pdf(d1)*sqrt(t)
    common=-a*pdf(d1)*sigma/(2*sqrt(t))
    theta=common-r*b*cdf(d2)+q*a*cdf(d1) if kind=='call' else common+r*b*cdf(-d2)-q*a*cdf(-d1)
    rho=t*b*cdf(d2) if kind=='call' else -t*b*cdf(-d2)
    return dict(zip(keys,(delta,gamma,vega,vega*.01,theta,theta/365,rho,rho*.01)))


def binomial(s,k,t,r,sigma,q=0,steps=100,kind='call',american=False):
    s,k,t,r,sigma,q=inputs(s,k,t,r,sigma,q,kind)
    if type(steps) is not int or not 1<=steps<=500 or type(american) is not bool:
        raise ValueError('integer steps 1..500 and boolean exercise style required')
    if t==0:return payoff(s,k,kind)
    if sigma==0:raise ValueError('zero volatility: use deterministic BSM limit')
    dt=t/steps;u=exp(sigma*sqrt(dt));d=1/u
    p=(exp((r-q)*dt)-d)/(u-d)
    if not 0<=p<=1:raise ValueError('no-arbitrage probability outside [0,1]; refine grid')
    v=[payoff(s*exp((2*j-steps)*log(u)),k,kind) for j in range(steps+1)]
    for n in range(steps-1,-1,-1):
        for j in range(n+1):
            cont=exp(-r*dt)*(p*v[j+1]+(1-p)*v[j])
            v[j]=max(cont,payoff(s*exp((2*j-n)*log(u)),k,kind)) if american else cont
    return v[0]


def implied_vol(price,s,k,t,r,q=0,kind='call'):
    inputs(s,k,t,r,.2,q,kind);number(price,'premium',0)
    if t==0:return None
    low=bs_price(s,k,t,r,0,q,kind);upper=s*exp(-q*t) if kind=='call' else k*exp(-r*t)
    if price<low-1e-10 or price>=upper:return None
    if abs(price-low)<=1e-10:return 0.0
    if bs_price(s,k,t,r,3,q,kind)<price:return None
    a,b=0.0,3.0
    for _ in range(100):
        m=(a+b)/2
        if bs_price(s,k,t,r,m,q,kind)<price:a=m
        else:b=m
    return (a+b)/2


def forward(s,t,r,q=0,k=None):
    s,_,t,r,_,q=inputs(s,1,t,r,.2,q,'call')
    f=s*exp((r-q)*t)
    if k is None:return f
    number(k,'delivery price',0)
    return s*exp(-q*t)-k*exp(-r*t)


def swap_value(notional,fixed,discounts,accruals,forwards):
    number(notional,'notional',0);number(fixed,'fixed rate',-.5,1)
    if not discounts or len(discounts)!=len(accruals) or len(discounts)!=len(forwards):
        raise ValueError('aligned nonempty cashflow arrays required')
    for d,a,f in zip(discounts,accruals,forwards):
        number(d,'discount',1e-12);number(a,'accrual',1e-12);number(f,'forward',-.5,1)
    return notional*sum(d*a*(fixed-f) for d,a,f in zip(discounts,accruals,forwards))


def hedge_ratio(spot_changes,future_changes):
    if len(spot_changes)!=len(future_changes) or len(spot_changes)<2:raise ValueError('aligned sample required')
    for x in [*spot_changes,*future_changes]:number(x)
    a,b=mean(spot_changes),mean(future_changes)
    den=sum((x-b)**2 for x in future_changes)
    return sum((x-a)*(y-b) for x,y in zip(spot_changes,future_changes))/den if den>0 else None


def var_es(losses,alpha=.95,weights=None):
    """Left quantile and worst-tail probability mass, including fractional boundary."""
    number(alpha,'confidence',.000001,.999999)
    if not losses:raise ValueError('losses required')
    weights=[1/len(losses)]*len(losses) if weights is None else list(weights)
    if len(weights)!=len(losses):raise ValueError('aligned weights required')
    for x in losses:number(x,'loss')
    for w in weights:number(w,'weight',0,1)
    if abs(sum(weights)-1)>1e-10:raise ValueError('weights must sum to one')
    pairs=sorted((x,w) for x,w in zip(losses,weights) if w>0)
    cum=0;v=pairs[-1][0]
    for x,w in pairs:
        cum+=w
        if cum+1e-14>=alpha:v=x;break
    remaining=1-alpha;tail=0
    for x,w in reversed(pairs):
        used=min(remaining,w);tail+=used*x;remaining-=used
        if remaining<=1e-14:break
    return {'var':v,'es':tail/(1-alpha)}


def normal_risk(mu,sigma,alpha=.95):
    number(mu);number(sigma,'loss standard deviation',0);number(alpha,'confidence',.5,.999)
    z=NormalDist().inv_cdf(alpha)
    return {'var':mu+z*sigma,'es':mu+pdf(z)*sigma/(1-alpha)}


def cva(discounts,epe,incremental_pd,lgd):
    number(lgd,'LGD',0,1)
    if not discounts or len(discounts)!=len(epe) or len(epe)!=len(incremental_pd):raise ValueError('aligned arrays required')
    for d,e,p in zip(discounts,epe,incremental_pd):number(d,'discount',1e-12);number(e,'EPE',0);number(p,'incremental PD',0,1)
    if sum(incremental_pd)>1+1e-12:raise ValueError('incremental PD exceeds one')
    return lgd*sum(d*e*p for d,e,p in zip(discounts,epe,incremental_pd))


def monte_carlo(s,k,t,r,sigma,q=0,kind='call',pairs=4000,seed=7):
    s,k,t,r,sigma,q=inputs(s,k,t,r,sigma,q,kind)
    if type(pairs) is not int or not 2<=pairs<=100000 or type(seed) is not int:raise ValueError('pairs 2..100000 and integer seed required')
    if t==0 or sigma==0:
        p=bs_price(s,k,t,r,sigma,q,kind);return {'price':p,'se':0.0,'lower':p,'upper':p,'pairs':pairs}
    rng=Random(seed);v=[]
    for _ in range(pairs):
        z=rng.gauss(0,1)
        v.append(exp(-r*t)*(payoff(s*exp((r-q-.5*sigma*sigma)*t+sigma*sqrt(t)*z),k,kind)+payoff(s*exp((r-q-.5*sigma*sigma)*t-sigma*sqrt(t)*z),k,kind))/2)
    p=mean(v);se=stdev(v)/sqrt(pairs)
    return {'price':p,'se':se,'lower':p-1.96*se,'upper':p+1.96*se,'pairs':pairs}


def hedge_path(prices,policy='scheduled_delta',fee=.0025,r=.03,sigma=.2,k=100):
    """Writer of one European call. Negative cash is explicit assumed borrowing."""
    if policy not in ('unhedged','static_delta','scheduled_delta'):raise ValueError('invalid policy')
    number(fee,'cost fraction',0,.1)
    if len(prices)<2:raise ValueError('at least two observations required')
    for s in prices:number(s,'spot',1e-8,1e8)
    n=len(prices)-1;dt=1/n;premium=bs_price(prices[0],k,1,r,sigma)
    shares=0 if policy=='unhedged' else greeks(prices[0],k,1,r,sigma)['delta']
    initial_fee=abs(shares)*prices[0]*fee;cash=premium-shares*prices[0]-initial_fee
    wealth=-initial_fee;prev=premium;rows=[];fees=initial_fee;interest_total=0
    max_borrow=max(-cash,0);max_deficit=max(-wealth,0)
    initial=dict(premium=premium,initial_delta=shares,initial_cash=cash,initial_wealth=wealth,initial_fee=initial_fee)
    for i,s in enumerate(prices[1:],1):
        before=wealth;opening_cash=cash;opening_shares=shares;interest=cash*(exp(r*dt)-1)
        mark=bs_price(s,k,1-i/n,r,sigma);market=shares*(s-prices[i-1]);settled=mark if i==n else 0
        target=0 if i==n or policy=='unhedged' else (greeks(s,k,1-i/n,r,sigma)['delta'] if policy=='scheduled_delta' else shares)
        trade=target-shares;cost=abs(trade)*s*fee
        cash+=interest-trade*s-cost-settled;shares=target;liability=0 if i==n else mark
        wealth=cash+shares*s-liability;fees+=cost;interest_total+=interest
        identity=before+interest+market+prev-mark-cost
        rows.append(dict(step=i,spot=s,opening_cash=opening_cash,opening_shares=opening_shares,opening_wealth=before,interest=interest,stock_pnl=market,option_previous=prev,option_mark=mark,trade=trade,fee=cost,settlement=settled,cash=cash,shares=shares,liability=liability,wealth=wealth,identity_residual=wealth-identity))
        max_borrow=max(max_borrow,-cash);max_deficit=max(max_deficit,-wealth);prev=mark
    return {**initial,'policy':policy,'fee_rate':fee,'final_pnl':wealth,'total_fees':fees,'total_interest':interest_total,'max_assumed_borrowing':max_borrow,'max_observed_deficit':max_deficit,'ledger':rows}


def margin_path(prices,buffer=0,initial=10,maintenance=7):
    """Hypothetical one-long-future ledger. Unfunded calls trigger immediate close."""
    number(buffer,'cash buffer',0);number(initial,'initial margin',1e-8);number(maintenance,'maintenance',0,initial)
    if len(prices)<2:raise ValueError('path required')
    for p in prices:number(p,'futures price',1e-8)
    capital=initial+buffer;cash=buffer;margin=initial;active=True;cum=0;rows=[]
    for i,p in enumerate(prices[1:],1):
        vm=p-prices[i-1] if active else 0;cum+=vm;margin+=vm
        requested=max(initial-margin,0) if active and margin<maintenance else 0
        paid=min(requested,max(cash,0));cash-=paid;margin+=paid;unmet=requested-paid
        closed=active and (unmet>1e-12 or i==len(prices)-1)
        if closed:cash+=margin;margin=0;active=False
        wealth=cash+margin
        rows.append(dict(step=i,price=p,variation=vm,cumulative_variation=cum,requested=requested,paid=paid,unmet=unmet,cash=cash,margin=margin,active=active,closed=closed,wealth=wealth,payable_gap=max(-cash,0),identity_residual=wealth-capital-cum))
    return rows
