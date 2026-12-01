"""Bounded engineering teaching models, SI unless an explicit suffix says otherwise.

Original synthetic inputs; no ATE control, material characterization or qualification.
"""
import math

KB_EV = 8.617333262145e-5


def positive(*values):
    if any(not math.isfinite(x) or x <= 0 for x in values):
        raise ValueError('Expected positive finite values')


def probability(*values):
    if any(not math.isfinite(x) or not 0 <= x <= 1 for x in values):
        raise ValueError('Expected probabilities in [0, 1]')


def wire_resistance(length=2e-3, diameter=25e-6, rho=2.44e-8):
    positive(length, diameter, rho)
    return rho * length / (math.pi * diameter**2 / 4)


def inductive_bounce(inductance=1e-9, delta_current=.1, rise_time=1e-9):
    positive(inductance, rise_time)
    if not math.isfinite(delta_current):
        raise ValueError('Current change must be finite')
    return inductance * delta_current / rise_time


def slab_resistance(thickness=50e-6, conductivity=3, area=100e-6):
    positive(thickness, conductivity, area)
    return thickness / (conductivity * area)


def mismatch(alpha_package=17e-6, alpha_die=2.6e-6, delta_t=100, distance=5e-3, height=100e-6):
    positive(distance, height)
    if any(not math.isfinite(x) for x in [alpha_package, alpha_die, delta_t]):
        raise ValueError('Expansion inputs must be finite')
    displacement = (alpha_package-alpha_die)*delta_t*distance
    return {'displacement_m': displacement, 'nominal_shear_strain': displacement/height}


def thermal_steady(power=5, r_top=8, r_jb=2, r_ba=10):
    positive(r_top, r_jb, r_ba)
    if not math.isfinite(power) or power < 0:
        raise ValueError('Power must be nonnegative')
    r_bottom = r_jb+r_ba
    tj = power/(1/r_top+1/r_bottom)
    qb = tj/r_bottom
    return {'junction_rise_k': tj, 'board_rise_k': qb*r_ba,
            'top_heat_w': tj/r_top, 'board_heat_w': qb}


def thermal_transient(power=5, duration=300, dt=1, r_top=8, r_jb=2, r_ba=10, c_j=2, c_b=12):
    """Two physical nodes, ambient=0 relative temperature; backward Euler.

    Qout at end-of-step and change of stored energy satisfy discrete balance.
    Time step controls accuracy; unconditional stability does not prove accuracy.
    """
    positive(duration, dt, r_top, r_jb, r_ba, c_j, c_b)
    if not math.isfinite(power) or power < 0 or duration/dt > 100000:
        raise ValueError('Nonnegative power and bounded number of steps required')
    tj=tb=t=energy_in=energy_out=0.0
    rows=[{'time_s':0.0,'junction_rise_k':0.0,'board_rise_k':0.0,'balance_j':0.0}]
    while t < duration:
        h=min(dt,duration-t)
        if h < 1e-12*duration:
            break
        a=c_j/h+1/r_top+1/r_jb; b=-1/r_jb; d=c_b/h+1/r_ba+1/r_jb
        u=c_j/h*tj+power; v=c_b/h*tb
        det=a*d-b*b
        tj,tb=(u*d-b*v)/det,(a*v-b*u)/det
        t+=h;energy_in+=power*h;energy_out+=(tj/r_top+tb/r_ba)*h
        rows.append({'time_s':t,'junction_rise_k':tj,'board_rise_k':tb,
                     'balance_j':energy_in-energy_out-c_j*tj-c_b*tb})
    return rows


def weibull(time=1000, beta=2, eta=1500):
    positive(beta, eta)
    if not math.isfinite(time) or time < 0:
        raise ValueError('Time must be finite and nonnegative')
    h=(time/eta)**beta
    hazard=(0.0 if beta>1 else 1/eta if beta==1 else math.inf) if time==0 else beta/eta*(time/eta)**(beta-1)
    return {'survival':math.exp(-h),'cdf':-math.expm1(-h),'hazard_per_time':hazard}


def life_records(records):
    data=list(records)
    if not data:
        raise ValueError('Records must not be empty')
    for t,event in data:
        positive(t)
        if type(event) not in (bool,int) or event not in (0,1):
            raise ValueError('Event must be 0 (right censored) or 1 (exact failure)')
    return data


def km(records):
    """Ties: failures use the risk set before failures AND censoring at that time."""
    data=life_records(records);risk=len(data);s=1.0;out=[]
    for t in sorted({row[0] for row in data}):
        failures=sum(event for tt,event in data if tt==t)
        censored=sum(1-event for tt,event in data if tt==t)
        s*=1-failures/risk
        out.append({'time':t,'at_risk':risk,'failures':failures,'censored':censored,'survival':s})
        risk-=failures+censored
    return out


def weibull_fit(records):
    """Exact failure / independent right censoring, common two-parameter Weibull.

    Profile scale out; solve monotone shape score by bracketed bisection in
    [0.02, 100]. Refuse unsupported/unidentifiable cases rather than fake a fit.
    Log-sum-exp weights avoid powering large lifetime numbers directly.
    """
    data=life_records(records);r=sum(e for _,e in data)
    if r<2:
        raise ValueError('At least two failures required; a fit is still not validation')
    logs=[math.log(t) for t,_ in data];failed_mean=math.fsum(math.log(t) for t,e in data if e)/r
    def score(beta):
        m=max(logs);weights=[math.exp(beta*(x-m)) for x in logs]
        return 1/beta+failed_mean-math.fsum(w*x for w,x in zip(weights,logs))/math.fsum(weights)
    lo,hi=.02,100.0
    if score(lo)<=0 or score(hi)>=0:
        raise ValueError('Finite shape not bracketed in the supported range')
    for _ in range(100):
        mid=(lo+hi)/2
        if score(mid)>0:lo=mid
        else:hi=mid
    beta=(lo+hi)/2;m=max(logs)
    log_sum=beta*m+math.log(math.fsum(math.exp(beta*(x-m)) for x in logs))
    eta=math.exp((log_sum-math.log(r))/beta)
    ll=r*math.log(beta)-r*beta*math.log(eta)+(beta-1)*math.fsum(math.log(t) for t,e in data if e)-r
    return {'beta':beta,'eta':eta,'failures':r,'censored':len(data)-r,'score':score(beta),'log_likelihood':ll}


def weibull_loglik(records,beta,eta):
    positive(beta,eta);data=life_records(records)
    return math.fsum((math.log(beta)-beta*math.log(eta)+(beta-1)*math.log(t) if e else 0)-(t/eta)**beta for t,e in data)


def arrhenius(use_k=328.15,stress_k=398.15,ea_ev=.7):
    positive(use_k,stress_k,ea_ev)
    return math.exp(ea_ev/KB_EV*(1/use_k-1/stress_k))


def zero_fail(n=77,confidence=.95):
    if type(n) is not int or n<=0 or not 0<confidence<1:
        raise ValueError('Positive integer sample and open confidence interval required')
    return -math.expm1(math.log1p(-confidence)/n)


def required_zero_fail(target_probability=.01,confidence=.95):
    if not 0<target_probability<1 or not 0<confidence<1:
        raise ValueError('Probabilities must be in (0,1)')
    return math.ceil(math.log1p(-confidence)/math.log1p(-target_probability))


def exponential_rate_upper(total_time=77000,confidence=.95):
    positive(total_time)
    if not 0<confidence<1:raise ValueError('Confidence must be in (0,1)')
    return -math.log1p(-confidence)/total_time


def guardband(true_value=1, sigma=.01, lower=.95,upper=1.05,guard=.01,bias=0):
    positive(sigma)
    if any(not math.isfinite(x) for x in [true_value,lower,upper,guard,bias]) or guard<0 or lower+guard>=upper-guard:
        raise ValueError('A nonempty finite acceptance window is required')
    cdf=lambda x:.5*(1+math.erf(x/math.sqrt(2)))
    return cdf((upper-guard-true_value-bias)/sigma)-cdf((lower+guard-true_value-bias)/sigma)


def classify(records,lower=.95,upper=1.05,guard=.01):
    if not math.isfinite(lower+upper+guard) or guard<0 or lower+guard>=upper-guard:
        raise ValueError('A nonempty acceptance window is required')
    tp=tn=fp=fn=0
    for true,measured in records:
        if not math.isfinite(true+measured):raise ValueError('Values must be finite')
        good=lower<=true<=upper;passed=lower+guard<=measured<=upper-guard
        if good and passed:tp+=1
        elif good:fn+=1
        elif passed:fp+=1
        else:tn+=1
    shipped=tp+fp;bad=tn+fp;good=tp+fn
    return {'good_pass':tp,'bad_fail':tn,'bad_pass':fp,'good_fail':fn,
            'shipped_defect_fraction':fp/shipped if shipped else None,
            'bad_escape_fraction':fp/bad if bad else None,
            'good_reject_fraction':fn/good if good else None}


def assembly_yield(die_yield=.98,bond_yield=.995,dies=4):
    probability(die_yield,bond_yield)
    if type(dies) is not int or dies<1:raise ValueError('Positive integer die count required')
    return die_yield**dies*bond_yield**(dies-1)


def throughput(test_time=1,index_time=.2,sites=4,efficiency=.8):
    positive(test_time,index_time)
    if type(sites) is not int or sites<1 or not 0<efficiency<=1:raise ValueError('Sites and efficiency out of range')
    return 3600*sites*efficiency/(test_time+index_time)
