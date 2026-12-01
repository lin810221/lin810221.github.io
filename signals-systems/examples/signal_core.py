"""Original finite-sequence teaching algorithms; explicit transform conventions.

Forward DFT has negative exponent and no scale; inverse has 1/N. Functions do
not acquire signals or claim infinite-domain transforms from finite records.
"""
import cmath,math


def positive(*values):
    if any(not math.isfinite(x) or x<=0 for x in values):raise ValueError('Expected positive finite values')


def sequence(values,limit=16384):
    v=[complex(x) for x in values]
    if not v or len(v)>limit or any(not math.isfinite(x.real) or not math.isfinite(x.imag) for x in v):raise ValueError('Expected nonempty bounded finite sequence')
    return v


def sinc(x):
    if not math.isfinite(x):raise ValueError('Finite argument required')
    return 1.0 if x==0 else math.sin(math.pi*x)/(math.pi*x)


def energy(x):return math.fsum(abs(v)**2 for v in sequence(x))


def rms(x):
    v=sequence(x);return math.sqrt(energy(v)/len(v))


def convolve(x,h):
    x=sequence(x);h=sequence(h);out=[0j]*(len(x)+len(h)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(h):out[i+j]+=a*b
    return out


def indexed_convolve(x,h,x_start=0,h_start=0):
    if type(x_start) is not int or type(h_start) is not int:raise ValueError('Index origins must be integers')
    return {'start':x_start+h_start,'values':convolve(x,h)}


def correlate(x,y):
    y=sequence(y)
    return {'start':1-len(y),'values':convolve(x,[a.conjugate() for a in reversed(y)])}


def circular_convolve(x,h,n):
    x=sequence(x);h=sequence(h)
    if type(n) is not int or n<max(len(x),len(h)) or n>16384:raise ValueError('N must fit both sequences')
    out=[0j]*n
    for i,a in enumerate(x):
        for j,b in enumerate(h):out[(i+j)%n]+=a*b
    return out


def dft(x,inverse=False):
    x=sequence(x,2048);n=len(x);sign=1 if inverse else -1
    return [sum(a*cmath.exp(sign*2j*math.pi*k*t/n) for t,a in enumerate(x))/(n if inverse else 1) for k in range(n)]


def fft(x,inverse=False):
    a=sequence(x);n=len(a)
    if n&(n-1):raise ValueError('Radix-2 FFT requires an exact power-of-two length')
    j=0
    for i in range(1,n):
        bit=n>>1
        while j&bit:j^=bit;bit>>=1
        j^=bit
        if i<j:a[i],a[j]=a[j],a[i]
    size=2
    while size<=n:
        wlen=cmath.exp((1 if inverse else -1)*2j*math.pi/size)
        for start in range(0,n,size):
            w=1+0j
            for j in range(size//2):
                u=a[start+j];v=a[start+j+size//2]*w
                a[start+j],a[start+j+size//2]=u+v,u-v;w*=wlen
        size*=2
    return [v/n for v in a] if inverse else a


def amplitude_spectrum(transform):
    """One-sided amplitude for a real sequence, coherent rectangular record.

    For general/noncoherent records these are bin amplitudes, not tone fits.
    """
    x=sequence(transform);n=len(x)
    return [abs(x[k])/n*(1 if k==0 or (n%2==0 and k==n//2) else 2) for k in range(n//2+1)]


def filter_df(b,a,x,past_x=None,past_y=None):
    b=sequence(b);a=sequence(a);x=sequence(x)
    if abs(a[0])==0:raise ValueError('Leading denominator coefficient must be nonzero')
    px=[0j]*(len(b)-1) if past_x is None else [complex(v) for v in past_x]
    py=[0j]*(len(a)-1) if past_y is None else [complex(v) for v in past_y]
    if len(px)!=len(b)-1 or len(py)!=len(a)-1 or any(not math.isfinite(v.real) or not math.isfinite(v.imag) for v in px+py):raise ValueError('State history lengths or values invalid')
    out=[]
    for value in x:
        y=(b[0]*value+sum(b[j]*px[j-1] for j in range(1,len(b)))-sum(a[j]*py[j-1] for j in range(1,len(a))))/a[0]
        out.append(y);px=([value]+px)[:len(px)];py=([y]+py)[:len(py)]
    return out


def frequency_response(b,a,omega):
    b=sequence(b);a=sequence(a)
    if not math.isfinite(omega):raise ValueError('Finite angular frequency required')
    z=cmath.exp(-1j*omega)
    den=sum(v*z**k for k,v in enumerate(a))
    if abs(den)<1e-14:raise ValueError('Response singular or numerically unsupported near a pole')
    return sum(v*z**k for k,v in enumerate(b))/den


def lowpass_fir(length=65,cutoff=.125):
    if type(length) is not int or length<3 or length>1025 or length%2!=1 or not 0<cutoff<.5:raise ValueError('Odd bounded tap count and cutoff in (0, .5) required')
    center=(length-1)/2
    taps=[2*cutoff*sinc(2*cutoff*(n-center))*(.54-.46*math.cos(2*math.pi*n/(length-1))) for n in range(length)]
    total=math.fsum(taps)
    return [v/total for v in taps]


def periodic_hann(n):
    if type(n) is not int or n<2 or n>16384:raise ValueError('Bounded integer length >= 2 required')
    return [.5-.5*math.cos(2*math.pi*k/n) for k in range(n)]


def alias_frequency(frequency,fs):
    positive(fs)
    if not math.isfinite(frequency):raise ValueError('Finite frequency required')
    return (frequency+fs/2)%fs-fs/2


def reconstruct_sinc(samples,times,fs,origin=0):
    x=sequence(samples);positive(fs)
    if type(origin) is not int:raise ValueError('Integer sample origin required')
    times=list(times)
    if len(times)>16384 or any(not math.isfinite(t) for t in times):raise ValueError('Bounded finite times required')
    return [sum(value*sinc(fs*t-(n+origin)) for n,value in enumerate(x)) for t in times]


def ct_exp_convolution(t,a=1,b=2):
    positive(a,b)
    if not math.isfinite(t):raise ValueError('Finite time required')
    if t<0:return 0.0
    if a==b:return t*math.exp(-a*t)
    # Reorder to avoid cancellation and overflow for large positive times.
    lo,hi=sorted([a,b])
    return math.exp(-lo*t)*(-math.expm1(-(hi-lo)*t))/(hi-lo)


def ct_exp_trapezoid(t,a=1,b=2,panels=100):
    positive(a,b)
    if not math.isfinite(t) or type(panels) is not int or not 1<=panels<=100000:raise ValueError('Invalid time or panel count')
    if t<=0:return 0.0
    step=t/panels
    values=[math.exp(-a*k*step-b*(t-k*step)) for k in range(panels+1)]
    return step*(math.fsum(values)-.5*(values[0]+values[-1]))


def rectangle_convolution(t,width_a=1,width_b=1):
    positive(width_a,width_b)
    if not math.isfinite(t):raise ValueError('Finite time required')
    return max(0.0,min(width_a,t)-max(0.0,t-width_b))


def rc_zoh(x,tau=1,dt=.1,initial=0):
    """Exact sampled first-order response to piecewise constant input.

    Returns N+1 states: element 0 is y(0), input k acts over [k dt,(k+1)dt).
    """
    positive(tau,dt);x=sequence(x);y=complex(initial)
    if not math.isfinite(y.real) or not math.isfinite(y.imag):raise ValueError('Finite initial state required')
    a=math.exp(-dt/tau);out=[y]
    for v in x:y=a*y+(1-a)*v;out.append(y)
    return out


def laplace_exponential(s,a=1,side='right'):
    positive(a);s=complex(s)
    if not math.isfinite(s.real) or not math.isfinite(s.imag) or side not in ['right','left']:raise ValueError('Invalid complex point or support')
    if (side=='right' and s.real<=-a) or (side=='left' and s.real>=-a):raise ValueError('Point outside the open ROC')
    return 1/(s+a)


def z_geometric(z,a=.5,side='right'):
    z=complex(z);a=complex(a)
    if not all(math.isfinite(v) for v in [z.real,z.imag,a.real,a.imag]) or abs(a)==0 or abs(z)==0 or side not in ['right','left']:raise ValueError('Nonzero finite points and valid support required')
    if (side=='right' and abs(z)<=abs(a)) or (side=='left' and abs(z)>=abs(a)):raise ValueError('Point outside the open ROC')
    return 1/(1-a/z)
