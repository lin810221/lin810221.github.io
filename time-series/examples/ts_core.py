"""Bounded, original time-series teaching models. Standard library only."""
import math,random,statistics

def vector(x,minimum=1,maximum=20000):
    x=[float(v) for v in x]
    if not minimum<=len(x)<=maximum or not all(math.isfinite(v) for v in x):raise ValueError('Finite bounded observations required')
    return x

def integer(x,low,high):
    if type(x) is not int or not low<=x<=high:raise ValueError('Integer outside supported range')
    return x

def aligned(*x):
    if len({len(v) for v in x})!=1:raise ValueError('Aligned observations required')

def mean(x):return statistics.fmean(vector(x))

def difference(x,lag=1,order=1):
    x=vector(x);integer(lag,1,len(x)-1);integer(order,0,4)
    for _ in range(order):
        if len(x)<=lag:raise ValueError('Insufficient differencing history')
        x=[x[i]-x[i-lag] for i in range(lag,len(x))]
    return x

def invert_difference(last,changes,lag=1):
    history=vector(last);changes=vector(changes);integer(lag,1,len(history));result=[]
    for change in changes:
        value=change+history[-lag];result.append(value);history.append(value)
    return result

def moving_average(x,window=3):
    x=vector(x);integer(window,1,len(x));return [None]*(window-1)+[statistics.fmean(x[i-window+1:i+1]) for i in range(window-1,len(x))]

def acf(x,maxlag=10):
    x=vector(x,2);integer(maxlag,0,len(x)-1);mu=statistics.fmean(x);den=sum((v-mu)**2 for v in x)
    if den<=0:raise ValueError('Constant sequence has undefined sample ACF')
    return [sum((x[t]-mu)*(x[t-k]-mu) for t in range(k,len(x)))/den for k in range(maxlag+1)]

def pacf(x,maxlag=5):
    """Durbin-Levinson from the common-denominator sample autocovariance."""
    r=acf(x,maxlag);result=[1.0];coeff=[]
    for k in range(1,maxlag+1):
        den=1-sum(coeff[j-1]*r[j] for j in range(1,k))
        if den<=1e-12:raise ValueError('Singular autocorrelation recursion')
        alpha=(r[k]-sum(coeff[j-1]*r[k-j] for j in range(1,k)))/den
        coeff=[coeff[j]-alpha*coeff[-1-j] for j in range(k-1)]+[alpha];result.append(alpha)
    return result

def ljung_box(x,lags=5):
    x=vector(x,3);integer(lags,1,len(x)-1);r=acf(x,lags);n=len(x);return n*(n+2)*sum(r[k]**2/(n-k) for k in range(1,lags+1))

def baseline(x,horizon=1,kind='naive',period=12):
    x=vector(x);integer(horizon,1,1000)
    if kind=='mean':return [statistics.fmean(x)]*horizon
    if kind=='naive':return [x[-1]]*horizon
    if kind=='drift':
        if len(x)<2:raise ValueError('Drift requires two observations')
        slope=(x[-1]-x[0])/(len(x)-1);return [x[-1]+(h+1)*slope for h in range(horizon)]
    if kind=='seasonal':
        integer(period,1,len(x));return [x[-period+h%period] for h in range(horizon)]
    raise ValueError('Unknown baseline')

def accuracy(actual,predicted,train=None,period=1):
    actual=vector(actual);predicted=vector(predicted);aligned(actual,predicted);err=[a-p for a,p in zip(actual,predicted)];out={'mae':statistics.fmean(abs(e) for e in err),'rmse':math.sqrt(statistics.fmean(e*e for e in err)),'bias':statistics.fmean(err)}
    if train is not None:
        d=difference(train,period);scale=statistics.fmean(abs(v) for v in d);sq=statistics.fmean(v*v for v in d);out.update(mase=out['mae']/scale if scale>0 else None,rmsse=out['rmse']/math.sqrt(sq) if sq>0 else None)
    return out

def pinball(actual,predicted,q=.5):
    actual=vector(actual);predicted=vector(predicted);aligned(actual,predicted)
    if not 0<q<1:raise ValueError('Quantile strictly between zero and one')
    return statistics.fmean(max(q*(a-p),(q-1)*(a-p)) for a,p in zip(actual,predicted))

def interval_score(actual,lower,upper,alpha=.1):
    actual=vector(actual);lower=vector(lower);upper=vector(upper);aligned(actual,lower,upper)
    if not 0<alpha<1 or any(l>u for l,u in zip(lower,upper)):raise ValueError('Ordered interval and valid alpha required')
    scores=[u-l+2/alpha*max(l-y,0)+2/alpha*max(y-u,0) for y,l,u in zip(actual,lower,upper)]
    return {'score':statistics.fmean(scores),'coverage':statistics.fmean(l<=y<=u for y,l,u in zip(actual,lower,upper)),'width':statistics.fmean(u-l for l,u in zip(lower,upper))}

def origins(n,initial,horizon=1,step=1,gap=0,window=None):
    integer(n,3,20000);integer(initial,2,n-1);integer(horizon,1,n);integer(step,1,n);integer(gap,0,n)
    if window is not None:integer(window,2,initial)
    result=[]
    for end in range(initial,n-gap-horizon+1,step):result.append({'start':0 if window is None else max(0,end-window),'end':end,'test_start':end+gap,'test_end':end+gap+horizon})
    if not result:raise ValueError('No complete forecast origins')
    return result

def ses(x,alpha=.3,initial=None):
    x=vector(x)
    if not 0<=alpha<=1:raise ValueError('Smoothing coefficient must be in [0,1]')
    level=x[0] if initial is None else float(initial)
    if not math.isfinite(level):raise ValueError('Finite initial level required')
    fitted=[];levels=[]
    for value in x:fitted.append(level);level=alpha*value+(1-alpha)*level;levels.append(level)
    return {'fitted':fitted,'levels':levels,'forecast':level}

def holt(x,alpha=.3,beta=.1,phi=1,horizon=6):
    x=vector(x,2);integer(horizon,1,1000)
    if not 0<=alpha<=1 or not 0<=beta<=1 or not 0<phi<=1:raise ValueError('Invalid smoothing or damping')
    level=x[0];trend=x[1]-x[0];fitted=[level]
    for value in x[1:]:
        fitted.append(level+phi*trend);old=level;level=alpha*value+(1-alpha)*(level+phi*trend);trend=beta*(level-old)+(1-beta)*phi*trend
    return {'fitted':fitted,'level':level,'trend':trend,'forecast':[level+trend*sum(phi**j for j in range(1,h+1)) for h in range(1,horizon+1)]}

def ar1_forecast(last,mu,phi,sigma,horizon=12):
    if not all(math.isfinite(v) for v in [last,mu,phi,sigma]) or abs(phi)>=1 or sigma<0:raise ValueError('Stationary AR1 and nonnegative innovation SD required')
    integer(horizon,1,1000);pred=[mu+phi**h*(last-mu) for h in range(1,horizon+1)];var=[sigma*sigma*sum(phi**(2*j) for j in range(h)) for h in range(1,horizon+1)]
    return {'mean':pred,'variance':var}

def ar1_simulate(phi=.7,n=200,seed=19,mu=0,sigma=1,burn=200):
    integer(n,2,10000);integer(burn,0,10000)
    if not all(math.isfinite(v) for v in [phi,mu,sigma]) or abs(phi)>=1 or sigma<0:raise ValueError('Stationary bounded AR1 required')
    rng=random.Random(seed);x=mu;result=[]
    for t in range(n+burn):
        x=mu+phi*(x-mu)+rng.gauss(0,sigma)
        if t>=burn:result.append(x)
    return result

def kalman_local(y,q=.1,r=1,m0=0,p0=1):
    y=list(y)
    if not 1<=len(y)<=20000 or any(v is not None and not math.isfinite(v) for v in y):raise ValueError('Finite values or None required')
    if not all(math.isfinite(v) for v in [q,r,m0,p0]) or q<0 or r<=0 or p0<0:raise ValueError('Q/P nonnegative, R positive required')
    m=m0;p=p0;rows=[]
    for t,value in enumerate(y):
        prior=m;variance=p+q;f=variance+r;k=0 if value is None else variance/f;innovation=None if value is None else value-prior;m=prior if value is None else prior+k*innovation;p=variance if value is None else (1-k)*variance
        rows.append({'t':t,'prior':prior,'prior_variance':variance,'innovation':innovation,'innovation_variance':f,'gain':k,'filtered':m,'filtered_variance':p})
    return rows

def periodogram(x):
    x=vector(x,2,512);n=len(x);mu=statistics.fmean(x);result=[]
    for k in range(n//2+1):
        real=sum((v-mu)*math.cos(2*math.pi*k*t/n) for t,v in enumerate(x));imag=-sum((v-mu)*math.sin(2*math.pi*k*t/n) for t,v in enumerate(x));power=(real*real+imag*imag)/n
        result.append({'frequency':k/n,'power':power})
    return result

def garch_variance(residuals,omega=.1,alpha=.1,beta=.8,initial=1):
    residuals=vector(residuals)
    if not all(math.isfinite(v) for v in [omega,alpha,beta,initial]) or omega<=0 or alpha<0 or beta<0 or alpha+beta>=1 or initial<=0:raise ValueError('Positive covariance-stationary GARCH required')
    h=initial;out=[]
    for eps in residuals:out.append(h);h=omega+alpha*eps*eps+beta*h
    return {'variance':out,'next':h,'long_run':omega/(1-alpha-beta)}

def garch_forecast(next_variance,omega=.1,alpha=.1,beta=.8,horizon=12):
    garch_variance([0],omega,alpha,beta,next_variance);integer(horizon,1,1000);long=omega/(1-alpha-beta)
    return [long+(alpha+beta)**(h-1)*(next_variance-long) for h in range(1,horizon+1)]

def lag_rows(x,lags=(1,2,12),horizon=1,window=3):
    """Origin is last available y; label is horizon steps later; rolling uses past only."""
    x=vector(x);lags=list(lags);integer(horizon,1,1000);integer(window,1,len(x))
    if not lags or len(set(lags))!=len(lags):raise ValueError('Unique lags required')
    for lag in lags:integer(lag,1,len(x)-1)
    start=max(max(lags)-1,window-1);rows=[]
    for origin in range(start,len(x)-horizon):
        rows.append({'origin':origin,'target':origin+horizon,'features':[x[origin-lag+1] for lag in lags]+[statistics.fmean(x[origin-window+1:origin+1])],'label':x[origin+horizon]})
    return rows

def block_resample(x,length=3,seed=19):
    """Circular moving-block resampling, not an automatic valid forecast interval."""
    x=vector(x);integer(length,1,len(x));rng=random.Random(seed);result=[]
    while len(result)<len(x):
        start=rng.randrange(len(x));result.extend(x[(start+j)%len(x)] for j in range(length))
    return result[:len(x)]

def conformal_radius(scores,alpha=.1):
    scores=vector(scores)
    if any(v<0 for v in scores) or not 0<alpha<1:raise ValueError('Nonnegative scores and valid alpha required')
    k=math.ceil((len(scores)+1)*(1-alpha))
    return None if k>len(scores) else sorted(scores)[k-1]

def reconcile(base,variances=(1,1,1)):
    """Diagonal-W projection for [total, child1, child2], not fitted MinT covariance."""
    base=vector(base);variances=vector(variances);aligned(base,variances)
    if len(base)!=3 or any(v<=0 for v in variances):raise ValueError('Three series and positive variances required')
    discrepancy=base[0]-base[1]-base[2];s=sum(variances);return [base[0]-variances[0]*discrepancy/s,base[1]+variances[1]*discrepancy/s,base[2]+variances[2]*discrepancy/s]

def croston(x,alpha=.1):
    x=vector(x)
    if any(v<0 for v in x) or not 0<alpha<=1:raise ValueError('Nonnegative demand and alpha in (0,1] required')
    positives=[i for i,v in enumerate(x) if v>0]
    if not positives:return {'croston':0,'sba':0,'size':0,'interval':None}
    first=positives[0];z=x[first];p=first+1;elapsed=0
    for value in x[first+1:]:
        elapsed+=1
        if value>0:z=alpha*value+(1-alpha)*z;p=alpha*elapsed+(1-alpha)*p;elapsed=0
    return {'croston':z/p,'sba':(1-alpha/2)*z/p,'size':z,'interval':p}

def cusum(x,reference=0,allowance=.5,threshold=5):
    x=vector(x)
    if not all(math.isfinite(v) for v in [reference,allowance,threshold]) or allowance<0 or threshold<=0:raise ValueError('Valid fixed monitoring parameters required')
    plus=minus=0;out=[]
    for value in x:
        plus=max(0,plus+value-reference-allowance);minus=min(0,minus+value-reference+allowance);out.append({'positive':plus,'negative':minus,'alarm':plus>threshold or minus< -threshold})
    return out

def lognormal_mean(log_mean,log_variance):
    if not math.isfinite(log_mean) or not math.isfinite(log_variance) or log_variance<0:raise ValueError('Finite log location and nonnegative variance required')
    return {'median':math.exp(log_mean),'mean':math.exp(log_mean+log_variance/2)}

def availability(rows,origin):
    """Last known vintage per event, using release index, never future final revisions."""
    integer(origin,0,20000);result={}
    for row in rows:
        event=row['event'];release=row['release'];value=float(row['value']);integer(event,0,20000);integer(release,event,20000)
        if not math.isfinite(value):raise ValueError('Finite vintage required')
        if release<=origin:
            if event not in result or release>result[event]['release']:result[event]={'release':release,'value':value}
            elif release==result[event]['release']:raise ValueError('Duplicate vintage release')
    return result
