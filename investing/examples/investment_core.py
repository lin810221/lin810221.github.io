"""Offline teaching calculations; inputs are assumptions, not market forecasts."""
import math,statistics
def number(x,low=None,high=None):
    if isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) or low is not None and x<low or high is not None and x>high:raise ValueError('finite number in range required')
    return x
def count(n):
    if isinstance(n,bool) or not isinstance(n,int) or not 1<=n<=120:raise ValueError('integer periods 1..120 required')
    return n
def weights(w):
    v=[number(x,0,1) for x in w]
    if not v or abs(sum(v)-1)>1e-10:raise ValueError('long-only weights must sum to one')
    return v
def returns(xs):return [number(x,-1) for x in xs]
def future(p,r,n):return number(p,0)*(1+number(r,-1))**count(n)
def present(f,r,n):
    number(r)
    if r<=-1:raise ValueError('discount rate above minus one required')
    return number(f,0)/(1+r)**count(n)
def real_rate(nominal,inflation):
    number(nominal,-1);number(inflation)
    if inflation<=-1:raise ValueError('positive price index required')
    return (1+nominal)/(1+inflation)-1
def total_return(start,end,distribution=0,cost=0):
    number(start);number(end,0);number(distribution,0);number(cost,0)
    if start<=0:raise ValueError('positive initial value required')
    return (end+distribution-cost-start)/start
def geometric(xs):
    v=returns(xs)
    if not v:raise ValueError('nonempty returns required')
    return math.prod(1+x for x in v)**(1/len(v))-1
def annualized(xs,periods=12):
    v=returns(xs);count(periods)
    if not v:raise ValueError('nonempty returns required')
    return math.prod(1+x for x in v)**(periods/len(v))-1
def sample_risk(xs,periods=12):
    v=returns(xs);count(periods)
    if len(v)<2:raise ValueError('at least two returns required')
    return {'mean':statistics.mean(v),'variance':statistics.variance(v),'volatility':statistics.stdev(v),'annual_volatility_iid':statistics.stdev(v)*math.sqrt(periods)}
def covariance(a,b):
    x=returns(a);y=returns(b)
    if len(x)!=len(y) or len(x)<2:raise ValueError('paired samples required')
    return statistics.covariance(x,y)
def portfolio(w,mu,cov):
    w=weights(w);n=len(w)
    if len(mu)!=n or len(cov)!=n or any(len(row)!=n for row in cov):raise ValueError('matching dimensions required')
    for x in mu:number(x)
    for i in range(n):
        for j in range(n):
            number(cov[i][j])
            if abs(cov[i][j]-cov[j][i])>1e-10:raise ValueError('symmetric covariance required')
    # LDL check, including singular positive semidefinite cases.
    l=[[0.0]*n for _ in range(n)];d=[]
    for i in range(n):
        z=cov[i][i]-sum(l[i][k]**2*d[k] for k in range(i))
        if z < -1e-12:raise ValueError('positive semidefinite covariance required')
        d.append(max(0,z));l[i][i]=1
        for j in range(i+1,n):
            residual=cov[j][i]-sum(l[j][k]*l[i][k]*d[k] for k in range(i))
            if d[i]>1e-14:l[j][i]=residual/d[i]
            elif abs(residual)>1e-10:raise ValueError('inconsistent singular covariance')
    variance=sum(w[i]*w[j]*cov[i][j] for i in range(n) for j in range(n))
    return {'expected':sum(a*b for a,b in zip(w,mu)),'variance':max(0,variance),'volatility':math.sqrt(max(0,variance))}
def two_asset(w,s1,s2,rho,mu1=.07,mu2=.03):
    number(w,0,1);number(s1,0);number(s2,0);number(rho,-1,1)
    return portfolio([w,1-w],[mu1,mu2],[[s1*s1,rho*s1*s2],[rho*s1*s2,s2*s2]])
def min_variance(s1,s2,rho):
    number(s1,0);number(s2,0);number(rho,-1,1);c=rho*s1*s2;den=s1*s1+s2*s2-2*c
    if den<=1e-14:return {'weight':.5,'degenerate':True}
    return {'weight':max(0,min(1,(s2*s2-c)/den)),'degenerate':False}
def drawdowns(xs):
    v=returns(xs);wealth=peak=1.0;out=[]
    for i,r in enumerate(v,1):wealth*=1+r;peak=max(peak,wealth);out.append({'period':i,'index':wealth,'drawdown':wealth/peak-1})
    return {'rows':out,'maximum_drawdown':min([0]+[r['drawdown'] for r in out])}
def historical_tail(xs,alpha=.95):
    v=returns(xs);number(alpha,0,1)
    if not v or alpha>=1:raise ValueError('nonempty sample and alpha below one required')
    losses=sorted([-r for r in v]);q=losses[max(0,math.ceil(alpha*len(v))-1)];mass=(1-alpha)*len(v);whole=int(math.floor(mass+1e-12));fraction=mass-whole;top=list(reversed(losses));tail=sum(top[:whole])+(fraction*top[whole] if fraction>1e-12 else 0)
    return {'var_loss':q,'es_loss':tail/mass,'alpha':alpha}
def bond(face,coupon,y,n):
    number(face,0);number(coupon,0);number(y);count(n)
    if face<=0 or y<=-1:raise ValueError('positive face and yield above minus one required')
    flows=[face*coupon+(face if t==n else 0) for t in range(1,n+1)];pv=[c/(1+y)**t for t,c in enumerate(flows,1)];p=sum(pv);duration=sum(t*v for t,v in enumerate(pv,1))/p
    return {'price':p,'macaulay':duration,'modified':duration/(1+y),'convexity':sum(t*(t+1)*v for t,v in enumerate(pv,1))/(p*(1+y)**2)}
def gordon(next_dividend,required,growth):
    number(next_dividend,0);number(required);number(growth)
    if required<=growth or growth<=-1:raise ValueError('required return above growth above minus one required')
    return next_dividend/(required-growth)
def capm(rf,beta,market):return number(rf)+number(beta)*(number(market)-rf)
def beta(a,b):
    var=statistics.variance(returns(b)) if len(b)>=2 else 0
    return covariance(a,b)/var if var>0 else None
def fx(local,currency):return (1+number(local,-1))*(1+number(currency,-1))-1
def fee_path(capital,gross,fee,n):return number(capital,0)*((1+number(gross,-1))*(1-number(fee,0,1)))**count(n)
def sharpe(xs,rf=0,periods=12):
    v=returns(xs);number(rf);count(periods)
    if len(v)<2:raise ValueError('two observations required')
    s=statistics.stdev(v);return (statistics.mean(v)-rf)/s*math.sqrt(periods) if s>0 else None
def active_risk(a,b,periods=12):
    x=returns(a);y=returns(b);count(periods)
    if len(x)!=len(y) or len(x)<2:raise ValueError('paired samples required')
    active=[p-q for p,q in zip(x,y)];s=statistics.stdev(active);return {'mean_active':statistics.mean(active),'tracking_error':s*math.sqrt(periods),'information_ratio':statistics.mean(active)/s*math.sqrt(periods) if s>0 else None}
def irr(flows):
    v=[number(x) for x in flows]
    if not 2<=len(v)<=121 or v[0]>=0:return None
    signs=[1 if x>0 else -1 for x in v if x]
    if sum(a!=b for a,b in zip(signs,signs[1:]))!=1:return None
    f=lambda r:sum(x/(1+r)**t for t,x in enumerate(v));lo=-.9;hi=1.0
    while f(hi)>0 and hi<1e6:hi=hi*2+1
    if f(lo)*f(hi)>0:return None
    for _ in range(120):
        mid=(lo+hi)/2
        if f(mid)>0:lo=mid
        else:hi=mid
    return (lo+hi)/2
def rebalance(holdings,target,fee=0):
    h=[number(x,0) for x in holdings];w=weights(target);number(fee,0,.5)
    if len(h)!=len(w):raise ValueError('matching dimensions required')
    total=sum(h);lo=0.;hi=total
    for _ in range(100):
        mid=(lo+hi)/2;cost=fee*sum(abs(mid*t-v) for t,v in zip(w,h))
        if mid+cost>total:hi=mid
        else:lo=mid
    net=(lo+hi)/2;end=[net*t for t in w];trades=[a-b for a,b in zip(end,h)];cost=fee*sum(abs(v) for v in trades)
    return {'holdings':end,'trades':trades,'fee':cost,'gross_traded':sum(abs(v) for v in trades),'wealth':net}
def apply_flow(holdings,requested,fee=0):
    h=[number(x,0) for x in holdings];number(requested);number(fee,0,.5);wealth=sum(h)
    if not h:raise ValueError('assets required')
    served=requested if requested>=0 else -min(-requested,wealth/(1+fee));cost=abs(served)*fee;ending=wealth+served-cost
    base=[x/wealth for x in h] if wealth else [1/len(h)]*len(h)
    return {'holdings':[max(0,ending)*w for w in base],'actual_flow':served,'fee':cost,'unmet':max(0,-requested+min(served,0))}
