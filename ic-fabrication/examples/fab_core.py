"""Original manufacturing teaching models; SI units unless a key says otherwise.

Analytic estimates and synthetic DOE are NOT calibrated process recipes or TCAD.
"""
import math
import statistics

Q=1.602176634e-19
K=1.380649e-23


def positive(**values):
    for name,value in values.items():
        if not math.isfinite(value) or value<=0:raise ValueError(f'{name} must be finite and positive')


def finite(**values):
    for name,value in values.items():
        if not math.isfinite(value):raise ValueError(f'{name} must be finite')


def mean_free_path(pressure=1.0,temperature=300.,diameter=0.37e-9):
    positive(pressure=pressure,temperature=temperature,diameter=diameter)
    return K*temperature/(math.sqrt(2)*math.pi*diameter**2*pressure)


def oxidation(t,linear=1e-11,parabolic=1e-18,initial=0.):
    """Deal-Grove with B/A=linear, B=parabolic; stable increment from x0."""
    positive(linear=linear,parabolic=parabolic)
    finite(time=t,initial=initial)
    if t<0 or initial<0:raise ValueError('time and initial oxide must be nonnegative')
    a=parabolic/linear
    base=a+2*initial
    increment=2*parabolic*t/(math.sqrt(base*base+4*parabolic*t)+base)
    return initial+increment


def lithography(wavelength=193e-9,na=1.35,k1=.35,k2=.5):
    positive(wavelength=wavelength,na=na,k1=k1,k2=k2)
    return dict(resolution=k1*wavelength/na,depth_of_focus=k2*wavelength/(na*na))


def etch_budget(thickness=100e-9,rate=1e-9,selectivity=10.,overetch=.2,mask_selectivity=4.):
    positive(thickness=thickness,rate=rate,selectivity=selectivity,mask_selectivity=mask_selectivity)
    finite(overetch=overetch)
    if overetch<0:raise ValueError('overetch fraction cannot be negative')
    clear_time=thickness/rate
    return dict(clear_time=clear_time,total_time=clear_time*(1+overetch),
                underlayer_loss=thickness*overetch/selectivity,
                mask_loss=thickness*(1+overetch)/mask_selectivity)


def diffusion(x,dose=1e17,budget=1e-15):
    """Semi-infinite limited-dose diffusion; integral from zero to infinity=dose."""
    positive(dose=dose,budget=budget);finite(depth=x)
    if x<0:raise ValueError('depth must be nonnegative')
    return dose/math.sqrt(math.pi*budget)*math.exp(-x*x/(4*budget))


def implant(x,dose=1e17,rp=60e-9,sigma=20e-9):
    """Normalized truncated Gaussian; ignores channeling, damage and activation."""
    positive(dose=dose,sigma=sigma);finite(depth=x,rp=rp)
    if x<0 or rp<0:raise ValueError('depth and range must be nonnegative')
    norm=sigma*math.sqrt(math.pi/2)*(1+math.erf(rp/(math.sqrt(2)*sigma)))
    return dose/norm*math.exp(-.5*((x-rp)/sigma)**2)


def thermal_budget(steps):
    if not steps:raise ValueError('at least one step required')
    total=0.
    for duration,diffusivity in steps:
        finite(duration=duration,diffusivity=diffusivity)
        if duration<0 or diffusivity<0:raise ValueError('duration and diffusivity cannot be negative')
        total+=duration*diffusivity
    return total


def ald(cycles=100,gpc=.1e-9,nucleation_delay=0):
    if any(not isinstance(v,int) or isinstance(v,bool) or v<0 for v in [cycles,nucleation_delay]):raise ValueError('nonnegative integer cycles required')
    positive(gpc=gpc)
    return max(0,cycles-nucleation_delay)*gpc


def sheet_resistance(resistivity=2e-8,thickness=40e-9):
    positive(resistivity=resistivity,thickness=thickness)
    return resistivity/thickness


def capability(values,lsl,usl):
    if len(values)<2:raise ValueError('need at least two measurements')
    for v in values:finite(measurement=v)
    finite(lsl=lsl,usl=usl)
    if usl<=lsl:raise ValueError('USL must exceed LSL')
    mean=statistics.mean(values);sd=statistics.stdev(values)
    if sd==0:raise ValueError('zero spread cannot estimate finite capability')
    return dict(mean=mean,sample_sd=sd,cp=(usl-lsl)/(6*sd),cpk=min(usl-mean,mean-lsl)/(3*sd))


def yield_models(defect_density=1e4,die_area=1e-5,clustering=2.):
    finite(defect_density=defect_density);positive(die_area=die_area,clustering=clustering)
    if defect_density<0:raise ValueError('defect density cannot be negative')
    lam=defect_density*die_area
    return dict(expected_defects=lam,poisson=math.exp(-lam),negative_binomial=math.exp(-clustering*math.log1p(lam/clustering)))


def coded_features(dose,focus,quadratic=True):
    finite(dose=dose,focus=focus)
    if abs(dose)>1.0000001 or abs(focus)>1.0000001:raise ValueError('coded factor range is [-1,1]')
    return [1.,dose,focus,dose*focus,dose*dose,focus*focus] if quadratic else [1.,dose,focus]


def synthetic_truth(dose,focus):
    coded_features(dose,focus)
    return (40-2*dose+.8*dose*focus+.6*dose*dose+4*focus*focus,
            90-8*dose+1.5*dose*focus-10*focus*focus)


def synthetic_design():
    """18 rows: nine factor combinations, two explicit symmetric perturbations."""
    result=[]
    for i,d in enumerate([-1.,0.,1.]):
        for j,f in enumerate([-1.,0.,1.]):
            cd,resist=synthetic_truth(d,f)
            for rep,sign in [(1,-1),(2,1)]:
                noise=.12+.02*((i+2*j)%3)
                result.append(dict(run=len(result)+1,dose_coded=d,focus_coded=f,replicate=rep,
                                   cd_nm=cd+sign*noise,resist_nm=resist-sign*noise*2))
    return result


def qr_fit(x,y):
    """Reorthogonalized modified Gram-Schmidt; explicit rank rejection."""
    if not x or not x[0] or len(x)!=len(y) or len(x)<len(x[0]):raise ValueError('overdetermined design required')
    cols=len(x[0]);rows=len(x)
    if any(len(row)!=cols for row in x):raise ValueError('rectangular design required')
    for row in x:
        for value in row:finite(design=value)
    for value in y:finite(response=value)
    basis=[];r=[[0.]*cols for _ in range(cols)]
    for j in range(cols):
        v=[x[i][j] for i in range(rows)]
        original=math.sqrt(sum(a*a for a in v))
        for _ in range(2):
            for k,b in enumerate(basis):
                projection=sum(a*bb for a,bb in zip(v,b));r[k][j]+=projection
                v=[a-projection*bb for a,bb in zip(v,b)]
        norm=math.sqrt(sum(a*a for a in v))
        if norm<=1e-12*max(1.,original):raise ValueError('rank-deficient or badly scaled design')
        r[j][j]=norm;basis.append([a/norm for a in v])
    rhs=[sum(a*b for a,b in zip(col,y)) for col in basis];coef=[0.]*cols
    for i in range(cols-1,-1,-1):coef[i]=(rhs[i]-sum(r[i][j]*coef[j] for j in range(i+1,cols)))/r[i][i]
    residual=[yy-sum(a*b for a,b in zip(row,coef)) for row,yy in zip(x,y)]
    return dict(coefficients=coef,sse=sum(v*v for v in residual),residuals=residual,degrees_of_freedom=rows-cols)


def predict(coefficients,dose,focus):
    features=coded_features(dose,focus,len(coefficients)==6)
    if len(coefficients)!=len(features):raise ValueError('supported model has three or six coefficients')
    return sum(a*b for a,b in zip(coefficients,features))


def process_window(cd_coeff,resist_coeff,points=41):
    if not isinstance(points,int) or isinstance(points,bool) or not 3<=points<=201:raise ValueError('grid points must be integer from 3 to 201')
    grid=[]
    for i in range(points):
        d=-1+2*i/(points-1)
        for j in range(points):
            f=-1+2*j/(points-1);cd=predict(cd_coeff,d,f);resist=predict(resist_coeff,d,f)
            # Floating roundoff at an exact specification boundary is not a physical margin.
            tol=1e-9
            grid.append(dict(dose_coded=d,focus_coded=f,cd_nm=cd,resist_nm=resist,passes=int(38-tol<=cd<=42+tol and resist>=75-tol)))
    return grid
