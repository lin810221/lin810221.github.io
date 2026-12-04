"""Original fixed-income teaching models. Regular dates and explicit curve scope."""
import math
from datetime import date

def num(x,lo=None,hi=None):
    if isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) or lo is not None and x<lo or hi is not None and x>hi:raise ValueError('finite number in stated domain required')
    return x
def integer(x,lo=1,hi=60):
    if isinstance(x,bool) or not isinstance(x,int) or not lo<=x<=hi:raise ValueError('bounded integer required')
    return x
def year_fraction(start,end,basis=365):
    if basis not in (360,365):raise ValueError('ACT/360 or ACT/365F only')
    a=date.fromisoformat(start);b=date.fromisoformat(end)
    if b<a:raise ValueError('chronological dates required')
    return (b-a).days/basis
def accrued(face,coupon,frequency,elapsed,period):
    num(face,0);num(coupon,0);integer(frequency,1,12);num(elapsed,0);num(period)
    if period<=0 or elapsed>period:raise ValueError('elapsed fraction inside coupon period required')
    return face*coupon/frequency*elapsed/period
def bond_flows(face,coupon,years,frequency=1):
    num(face,0);num(coupon,0);integer(years);integer(frequency,1,12)
    if face<=0:raise ValueError('positive face required')
    return [(i/frequency,face*coupon/frequency+(face if i==years*frequency else 0)) for i in range(1,years*frequency+1)]
def price_yield(face,coupon,years,y,frequency=1):
    num(y);integer(frequency,1,12)
    if y/frequency<-.5:raise ValueError('teaching numerical range requires yield/frequency >= -0.5')
    logq=math.log1p(y/frequency)
    return sum(c*math.exp(-t*frequency*logq) for t,c in bond_flows(face,coupon,years,frequency))
def yield_to_maturity(price,face,coupon,years,frequency=1):
    num(price)
    if price<=0:raise ValueError('positive full price required')
    lo=-.5*frequency;hi=10.
    if not price_yield(face,coupon,years,hi,frequency)<=price<=price_yield(face,coupon,years,lo,frequency):return None
    for _ in range(120):
        mid=(lo+hi)/2
        if price_yield(face,coupon,years,mid,frequency)>price:lo=mid
        else:hi=mid
    return (lo+hi)/2
def yield_risk(face,coupon,years,y,frequency=1):
    p=price_yield(face,coupon,years,y,frequency);q=1+y/frequency;flows=bond_flows(face,coupon,years,frequency)
    mac=sum(t*c*q**(-frequency*t) for t,c in flows)/p;modified=mac/q;convexity=sum(t*(t+1/frequency)*c*q**(-frequency*t-2) for t,c in flows)/p
    return dict(price=p,macaulay=mac,modified=modified,convexity=convexity,dv01=p*modified*.0001)
class Curve:
    """Continuous zero nodes, log-discount interpolation from (0, 1), no extrapolation."""
    def __init__(self,times,rates):
        self.times=[num(t,0,60) for t in times];self.rates=[num(z,-.5,1) for z in rates]
        if not self.times or len(self.times)!=len(self.rates) or self.times[0]<=0 or any(b<=a for a,b in zip(self.times,self.times[1:])):raise ValueError('aligned strictly increasing positive nodes required')
    def df(self,t):
        num(t,0,self.times[-1])
        if t==0:return 1.
        a=0.;la=0.
        for b,z in zip(self.times,self.rates):
            lb=-b*z
            if t<=b:return math.exp(la+(lb-la)*(t-a)/(b-a))
            a=b;la=lb
        raise ValueError('outside curve')
    def bump(self,shifts):
        if isinstance(shifts,(int,float)) and not isinstance(shifts,bool):shifts=[shifts]*len(self.times)
        if len(shifts)!=len(self.times):raise ValueError('one continuous-rate shift per node required')
        return Curve(self.times,[z+num(d) for z,d in zip(self.rates,shifts)])
    def zero(self,t):
        num(t)
        if t<=0:raise ValueError('positive maturity for zero rate')
        return -math.log(self.df(t))/t
def pv(flows,curve):return sum(num(c)*curve.df(num(t,0)) for t,c in flows)
def curve_risk(flows,curve):
    flows=list(flows);p=pv(flows,curve)
    if p<=0:raise ValueError('positive value for normalized duration required')
    dollar=sum(t*c*curve.df(t) for t,c in flows);second=sum(t*t*c*curve.df(t) for t,c in flows);h=.0001;down=pv(flows,curve.bump(-h));up=pv(flows,curve.bump(h))
    return dict(price=p,duration=dollar/p,convexity=second/p,dollar_duration=dollar,dollar_convexity=second,dv01=(down-up)/2)
def key_dv01(flows,curve):
    flows=list(flows);out=[]
    for k in range(len(curve.times)):
        shift=[0.]*len(curve.times);shift[k]=.0001;up=pv(flows,curve.bump(shift));shift[k]=-.0001;down=pv(flows,curve.bump(shift));out.append((down-up)/2)
    return out
def par_coupon(curve,years,frequency=1):
    integer(years);integer(frequency,1,12);annuity=sum(curve.df(i/frequency)/frequency for i in range(1,years*frequency+1));return (1-curve.df(years))/annuity
def bootstrap_par(coupons):
    rates=[];dfs=[]
    for i,c in enumerate(coupons,1):
        num(c);den=1+c
        if den<=0:raise ValueError('positive final cash flow required')
        d=(1-c*sum(dfs))/den
        if d<=0:raise ValueError('nonpositive implied discount factor')
        dfs.append(d);rates.append(-math.log(d)/i)
    return Curve(list(range(1,len(rates)+1)),rates)
def forward(curve,start,end):
    num(start,0);num(end)
    if end<=start:raise ValueError('positive forward interval required')
    ratio=curve.df(start)/curve.df(end);return dict(simple=(ratio-1)/(end-start),continuous=math.log(ratio)/(end-start))
def zspread(price,flows,curve):
    num(price)
    flows=list(flows)
    if price<=0 or not flows or any(t<=0 or c<0 for t,c in flows):raise ValueError('positive price, positive dates and nonnegative promised flows required')
    def value(s):return sum(c*curve.df(t)*math.exp(-s*t) for t,c in flows)
    lo=-.5;hi=1.
    if not value(hi)<=price<=value(lo):return None
    for _ in range(120):
        mid=(lo+hi)/2
        if value(mid)>price:lo=mid
        else:hi=mid
    return (lo+hi)/2
def credit_zero(face,curve,t,hazard,recovery):
    num(face,0);num(hazard,0,1);num(recovery,0,1);num(t,0)
    survival=math.exp(-hazard*t);p=face*curve.df(t)*(survival+recovery*(1-survival))
    return dict(price=p,survival=survival,expected_loss_fraction=(1-recovery)*(1-survival),approx_cds_spread=hazard*(1-recovery))
def expected_loss(exposure,probability,lgd):return num(exposure,0)*num(probability,0,1)*num(lgd,0,1)
def repo(collateral,haircut,rate,days,basis=365):
    num(collateral,0);num(haircut,0,1);num(rate);num(days,0)
    if basis not in (360,365) or 1+rate*days/basis<0:raise ValueError('valid simple repo interest required')
    loan=collateral*(1-haircut);return dict(loan=loan,initial_equity=collateral-loan,interest=loan*rate*days/basis,repayment=loan*(1+rate*days/basis))
def overnight(rates,day_weights,basis=360):
    if basis not in (360,365) or len(rates)!=len(day_weights) or not rates:raise ValueError('aligned overnight observations required')
    product=1.;days=0
    for r,d in zip(rates,day_weights):
        num(r);num(d)
        if d<=0 or 1+r*d/basis<=0:raise ValueError('positive accrual factors and day weights required')
        product*=1+r*d/basis;days+=d
    return dict(factor=product,annualized=(product-1)*basis/days)
def tips_principal(face,index_ratio):return num(face,0)*num(index_ratio,0)
def tips_redemption(face,index_ratio):return max(num(face,0),tips_principal(face,index_ratio))
def swap(curve,years,fixed,notional=100):
    num(fixed);num(notional,0);integer(years);annuity=sum(curve.df(i) for i in range(1,years+1));floating=1-curve.df(years)
    return dict(par_rate=floating/annuity,fixed_pv=notional*fixed*annuity,floating_pv=notional*floating,receive_fixed=notional*(fixed*annuity-floating))
def multicurve_swap(discounts,forwards,accruals,fixed,notional=100):
    if not discounts or len(discounts)!=len(forwards) or len(discounts)!=len(accruals):raise ValueError('aligned swap payments required')
    num(fixed);num(notional,0);annuity=sum(num(d,0)*num(a,0) for d,a in zip(discounts,accruals));floating=sum(num(d,0)*num(a,0)*num(f) for d,a,f in zip(discounts,accruals,forwards))
    if annuity<=0:raise ValueError('positive discounted annuity required')
    return dict(par_rate=floating/annuity,receive_fixed=notional*(fixed*annuity-floating))
def fra_settlement(notional,rate,fixed,accrual):
    num(notional,0);num(rate);num(fixed);num(accrual,0)
    if 1+rate*accrual<=0:raise ValueError('positive settlement denominator required')
    return notional*(rate-fixed)*accrual/(1+rate*accrual)
def hedge_units(target_dv01,instrument_dv01):
    num(target_dv01);num(instrument_dv01)
    if abs(instrument_dv01)<1e-12:return None
    return -target_dv01/instrument_dv01
