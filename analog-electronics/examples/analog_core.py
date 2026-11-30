"""Original, bounded textbook models. SI units; no vendor-device guarantee."""
import cmath
import math

KB=1.380649e-23
QE=1.602176634e-19


def real(x,*,positive=False,nonnegative=False):
    if isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x):raise ValueError('finite real parameter required')
    if positive and x<=0 or nonnegative and x<0:raise ValueError('parameter outside physical model domain')
    return float(x)


def thermal_voltage(temperature=300):
    return KB*real(temperature,positive=True)/QE


def bisect(fn,low,high,*,iterations=120):
    real(low);real(high)
    if low>=high:raise ValueError('ordered bracket required')
    a,b=fn(low),fn(high);real(a);real(b)
    if a==0:return low
    if b==0:return high
    if a*b>0:raise ValueError('root not bracketed')
    for _ in range(iterations):
        mid=(low+high)/2;value=fn(mid);real(value)
        if value==0:return mid
        if (value>0)==(a>0):low,a=mid,value
        else:high=mid
    return (low+high)/2


def diode_current(voltage,isat=1e-12,ideality=1,temperature=300):
    real(voltage);real(isat,positive=True);real(ideality,positive=True)
    exponent=voltage/(ideality*thermal_voltage(temperature))
    if exponent>650:raise ValueError('voltage outside exponential model budget')
    return isat*math.expm1(exponent)


def diode_bias(source=5,resistance=1000,isat=1e-12,ideality=1,temperature=300):
    real(source,nonnegative=True);real(resistance,positive=True);real(isat,positive=True);real(ideality,positive=True)
    vt=ideality*thermal_voltage(temperature)
    # Solve in current coordinates, avoiding exponential overflow at the source voltage.
    current=0 if source==0 else bisect(lambda i:resistance*i+vt*math.log1p(i/isat)-source,0,source/resistance)
    voltage=source-resistance*current
    return {'current_a':current,'voltage_v':voltage,'dynamic_ohm':vt/(current+isat),'kvl_residual_v':source-voltage-resistance*current}


def bjt_bias(vcc=9,rtop=68000,rbottom=15000,rc=3300,re=1000,beta=100,isat=1e-15,temperature=300):
    for v in [vcc,rtop,rbottom,rc,re,beta,isat]:real(v,positive=True)
    vt=thermal_voltage(temperature);vth=vcc*rbottom/(rtop+rbottom);rth=rtop*rbottom/(rtop+rbottom)
    return bjt_base_bias(vth,rth,vcc,rc,re,beta,isat,temperature)


def bjt_base_bias(vth,rth,vcc,rc,re,beta=100,isat=1e-15,temperature=300):
    for v in [vth,vcc,rc,re,beta,isat]:real(v,positive=True)
    real(rth,nonnegative=True);vt=thermal_voltage(temperature)
    ib=bisect(lambda i:i*(rth+(beta+1)*re)+vt*math.log1p(beta*i/isat)-vth,0,vth/(rth+(beta+1)*re))
    ic=beta*ib;ie=ic+ib;ve=ie*re;vb=vth-ib*rth;vc=vcc-ic*rc
    if vc<=vb:raise ValueError('forward-active BJT model invalid: collector-base junction not reverse biased')
    gm=(ic+isat)/vt
    return {'ib_a':ib,'ic_a':ic,'ie_a':ie,'vb_v':vb,'ve_v':ve,'vc_v':vc,'vce_v':vc-ve,'vbe_v':vb-ve,'gm_s':gm,'rpi_ohm':beta/gm,'vth_v':vth,'rth_ohm':rth,'region':'forward-active','assumptions':'exponential transport, constant beta, no Early effect or high injection'}


def parallel(*values):
    for v in values:real(v,positive=True)
    if not values:raise ValueError('at least one positive resistance')
    return 1/sum(1/v for v in values)


def ce_gain(gm,beta,collector_load,emitter_impedance=0,source_resistance=0,bias_resistance=None):
    for v in [gm,beta,collector_load]:real(v,positive=True)
    real(source_resistance,nonnegative=True)
    z=complex(emitter_impedance)
    if not math.isfinite(z.real) or not math.isfinite(z.imag):raise ValueError('finite impedance')
    rpi=beta/gm;rin_base=rpi+(beta+1)*z
    rin=rin_base if bias_resistance is None else 1/(1/rin_base+1/real(bias_resistance,positive=True))
    base_gain=-beta*collector_load/rin_base
    return {'base_gain':base_gain,'source_gain':base_gain*rin/(source_resistance+rin),'input_ohm':rin}


def mos_current(vgs,vds,beta=.02,vth=1,channel_lambda=0):
    real(vgs);real(vds,nonnegative=True);real(beta,positive=True);real(vth);real(channel_lambda,nonnegative=True)
    ov=vgs-vth
    if ov<=0:return {'id_a':0.0,'region':'cutoff','gm_s':0.0,'gds_s':0.0}
    if vds<ov:
        base=beta*(ov*vds-.5*vds*vds)
        return {'id_a':base*(1+channel_lambda*vds),'region':'triode','gm_s':beta*vds*(1+channel_lambda*vds),'gds_s':beta*(ov-vds)*(1+channel_lambda*vds)+base*channel_lambda}
    base=.5*beta*ov*ov
    return {'id_a':base*(1+channel_lambda*vds),'region':'saturation','gm_s':beta*ov*(1+channel_lambda*vds),'gds_s':base*channel_lambda}


def mos_follower(vg=2,rs=1000,vdd=9,beta=.02,vth=1):
    for v in [vg,rs,vdd,beta]:real(v,positive=True)
    real(vth)
    if vg<=vth:raise ValueError('positive overdrive required')
    high=min(vg-vth,vdd)*.999999
    vs=bisect(lambda v:v/rs-mos_current(vg-v,vdd-v,beta,vth)['id_a'],0,high)
    d=mos_current(vg-vs,vdd-vs,beta,vth)
    if d['region']!='saturation':raise ValueError('source-follower gain model requires saturation')
    return {'source_v':vs,'id_a':vs/rs,'gain':d['gm_s']*rs/(1+d['gm_s']*rs),'region':d['region']}


def diff_pair(vdiff,tail=.002,beta=100,temperature=300):
    real(vdiff);real(tail,positive=True);real(beta,positive=True)
    alpha=beta/(beta+1);total=alpha*tail;d=math.tanh(vdiff/(2*thermal_voltage(temperature)))
    return {'ic1_a':total*(1+d)/2,'ic2_a':total*(1-d)/2,'difference_a':total*d,'total_collector_a':total,'assumptions':'matched BJT, active region, ideal tail, constant beta'}


def mirror(reference,beta=100,ratio=1):
    for v in [reference,beta,ratio]:real(v,positive=True)
    return reference*ratio/(1+(1+ratio)/beta)


def opamp_closed(frequency,closed_gain=10,a0=100000,pole_hz=10):
    real(frequency,nonnegative=True);real(closed_gain,positive=True);real(a0,positive=True);real(pole_hz,positive=True)
    a=a0/(1+1j*frequency/pole_hz)
    return a/(1+a/closed_gain)


def sallen_key(frequency,resistance=10000,capacitance=1e-8,gain=3-math.sqrt(2)):
    real(frequency,nonnegative=True);real(resistance,positive=True);real(capacitance,positive=True);real(gain,positive=True)
    if gain>=3:raise ValueError('equal-component ideal Sallen-Key requires gain below 3 for stable poles')
    z=2j*math.pi*frequency*resistance*capacitance
    return gain/(1+(3-gain)*z+z*z)


def noise(resistance,bandwidth,temperature=300,voltage_density=0,current_density=0):
    real(resistance,positive=True);real(bandwidth,positive=True);real(temperature,positive=True)
    real(voltage_density,nonnegative=True);real(current_density,nonnegative=True)
    thermal=4*KB*temperature*resistance
    density=math.sqrt(thermal+voltage_density**2+(current_density*resistance)**2)
    return {'resistor_density_v_sqrt_hz':math.sqrt(thermal),'total_density_v_sqrt_hz':density,'rms_v':density*math.sqrt(bandwidth),'assumptions':'uncorrelated white sources, brick-wall equivalent noise bandwidth'}


def loop_metrics(a0=100000,pole1=10,pole2=1e6,feedback=.1):
    for v in [a0,pole1,pole2,feedback]:real(v,positive=True)
    def loop(f):return a0*feedback/((1+1j*f/pole1)*(1+1j*f/pole2))
    if abs(loop(0))<=1:raise ValueError('DC loop gain must exceed unity')
    f=10**bisect(lambda log:math.log10(abs(loop(10**log))),-9,15)
    phase=math.degrees(cmath.phase(loop(f)))
    return {'crossover_hz':f,'phase_margin_deg':180+phase,'assumptions':'minimum-phase stable two-real-pole open loop; scalar negative feedback'}


def harmonics(samples,cycles=1,count=5):
    values=[real(v) for v in samples]
    if len(values)<32 or type(cycles) is not int or cycles<1 or type(count) is not int or count<2 or count*cycles>=len(values)/2:raise ValueError('uniform coherent sample grid and resolvable harmonics required')
    dc=math.fsum(values)/len(values);amps=[]
    for k in range(1,count+1):
        z=sum((v-dc)*cmath.exp(-2j*math.pi*k*cycles*i/len(values)) for i,v in enumerate(values))
        amps.append(2*abs(z)/len(values))
    if amps[0]<=1e-15:raise ValueError('nonzero fundamental required for THD')
    return {'dc':dc,'peak_amplitudes':amps,'fundamental_rms':amps[0]/math.sqrt(2),'thd':math.sqrt(sum(a*a for a in amps[1:]))/amps[0],'assumptions':'coherent uniform samples, rectangular window, specified harmonics only; not THD+N'}


def interpolate(rows,times):
    if len(rows)<2:raise ValueError('at least two time points')
    if any(b[0]<=a[0] for a,b in zip(rows,rows[1:])):raise ValueError('strictly increasing time grid')
    times=list(times)
    if any(b<a for a,b in zip(times,times[1:])):raise ValueError('ordered target times required')
    out=[];j=0
    for t in times:
        real(t)
        if t<rows[0][0] or t>rows[-1][0]:raise ValueError('interpolation outside simulated interval')
        while j<len(rows)-2 and rows[j+1][0]<t:j+=1
        a,b=rows[j],rows[j+1];f=(t-a[0])/(b[0]-a[0]);out.append(a[1]+f*(b[1]-a[1]))
    return out
