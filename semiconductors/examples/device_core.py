"""Original SI teaching models. Equilibrium, nondegenerate, fully ionized Si.

Not a general TCAD, quantum transport, measured process or reliability model.
All inputs are SI; conversions are explicit at CLI and browser boundaries.
"""
from dataclasses import dataclass
import math

Q = 1.602176634e-19
K = 1.380649e-23
H = 6.62607015e-34
C = 299792458.0
EPS0 = 8.8541878188e-12
EPS_SI = 11.7 * EPS0  # teaching material parameter
NI = 1e16  # explicit 300 K teaching parameter; m^-3


def positive(**values):
    for key, value in values.items():
        if not math.isfinite(value) or value <= 0:
            raise ValueError(f'{key} must be positive and finite')


def thermal(t=300.0):
    positive(temperature=t)
    return K * t / Q


def neutrality(net, ni=NI):
    """Return equilibrium n,p without catastrophic cancellation."""
    positive(ni=ni)
    if not math.isfinite(net):
        raise ValueError('net doping must be finite')
    majority = (abs(net) + math.hypot(net, 2 * ni)) / 2
    minority = ni * (ni / majority)
    return (majority, minority) if net >= 0 else (minority, majority)


def fermi(energy_ev, ef_ev=0.0, t=300.0):
    x = (energy_ev - ef_ev) / thermal(t)
    if x >= 0:
        e = math.exp(-x)
        return e / (1 + e)
    e = math.exp(x)
    return 1 / (1 + e)


def depletion(na=1e22, nd=1e23, bias=0.0, ni=NI, t=300.0, eps=EPS_SI):
    positive(na=na, nd=nd, ni=ni, eps=eps)
    vt = thermal(t)
    if na <= 10 * ni or nd <= 10 * ni:
        raise ValueError('depletion model requires clearly extrinsic doping')
    vbi = vt * (math.log(na / ni) + math.log(nd / ni))
    barrier = vbi - bias
    if not math.isfinite(barrier) or barrier <= 0:
        raise ValueError('remaining barrier must be positive')
    width = math.sqrt(2 * eps * barrier / Q * (1 / na + 1 / nd))
    xp = width * nd / (na + nd)
    xn = width * na / (na + nd)
    return dict(vbi=vbi, barrier=barrier, width=width, xp=xp, xn=xn,
                emax=Q * na * xp / eps, capacitance=eps / width)


def diode(v, js=1e-8, ideality=1.0, t=300.0):
    positive(js=js, ideality=ideality)
    x = v / (ideality * thermal(t))
    if not math.isfinite(x) or x > 650:
        raise ValueError('voltage outside numerical model domain')
    return js * math.expm1(x)


def mos_threshold(na=1e22, tox=10e-9, vfb=0.0, vsb=0.0, ni=NI, t=300.0):
    positive(na=na, tox=tox, ni=ni)
    phi = thermal(t) * math.log(na / ni)
    if phi <= 0 or vsb < 0 or not math.isfinite(vsb + vfb):
        raise ValueError('p-type extrinsic body and nonnegative VSB required')
    cox = 3.9 * EPS0 / tox
    gamma = math.sqrt(2 * Q * EPS_SI * na) / cox
    return dict(phi=phi, cox=cox, gamma=gamma,
                threshold=vfb + 2 * phi + gamma * math.sqrt(2 * phi + vsb))


def mos_current(vgs, vds, vt=0.7, beta=1e-3):
    positive(beta=beta)
    if vds < 0 or not math.isfinite(vgs + vds + vt):
        raise ValueError('finite voltages and nonnegative VDS required')
    over = vgs - vt
    if over <= 0:
        return 0.0
    return beta * (over * vds - vds * vds / 2) if vds < over else beta * over * over / 2


def mos_charge(psi, na=1e22, ni=NI, t=300.0):
    """Exact equilibrium Boltzmann charge in a semi-infinite ideal p body.

    Zero field in the bulk; minority carriers respond quasi-statically.
    This is NOT the high-frequency inversion capacitance.
    """
    positive(na=na, ni=ni)
    if not math.isfinite(psi):
        raise ValueError('finite surface potential required')
    n0, p0 = neutrality(-na, ni)
    u = psi / thermal(t)
    if abs(u) > 80:
        raise ValueError('surface potential outside Boltzmann teaching domain')
    if abs(u) < 1e-4:
        # expm1(x)-x loses relative precision near zero; explicit series.
        fm = u*u*(0.5-u/6+u*u/24-u*u*u/120)
        fp = u*u*(0.5+u/6+u*u/24+u*u*u/120)
    else:
        fm, fp = math.expm1(-u)+u, math.expm1(u)-u
    magnitude = math.sqrt(max(0, 2 * EPS_SI * K * t * (p0 * fm + n0 * fp)))
    return -math.copysign(magnitude, psi) if psi else 0.0


def mos_surface(vg, na=1e22, tox=10e-9, vfb=0.0, ni=NI, t=300.0):
    positive(tox=tox)
    if not math.isfinite(vg + vfb):
        raise ValueError('finite gate and flat-band voltages required')
    cox = 3.9 * EPS0 / tox
    def residual(psi):
        return vfb + psi - mos_charge(psi, na, ni, t) / cox - vg
    lo, hi = -60 * thermal(t), 60 * thermal(t)
    if residual(lo) > 0 or residual(hi) < 0:
        raise ValueError('gate voltage outside bracket')
    for _ in range(90):
        mid = (lo + hi) / 2
        if residual(mid) > 0:
            hi = mid
        else:
            lo = mid
    psi = (lo + hi) / 2
    return dict(psi=psi, charge=mos_charge(psi, na, ni, t), residual=residual(psi))


def bernoulli(x):
    if abs(x) < 1e-5:
        return 1 - x / 2 + x*x/12 - x**4/720
    if x > 700:
        return 0.0
    if x < -700:
        return -x
    return x / math.expm1(x)


def tridiagonal(lower, diagonal, upper, rhs):
    n = len(diagonal)
    d, b = list(diagonal), list(rhs)
    for i in range(1, n):
        factor = lower[i-1] / d[i-1]
        d[i] -= factor * upper[i-1]
        b[i] -= factor * b[i-1]
    result = [0.0] * n
    result[-1] = b[-1] / d[-1]
    for i in range(n-2, -1, -1):
        result[i] = (b[i] - upper[i] * result[i+1]) / d[i]
    return result


@dataclass
class Junction:
    x: list
    psi: list
    electrons: list
    holes: list
    doping: list
    field_edges: list
    iterations: int
    residual: float
    vt: float
    eps: float

    def diagnostics(self):
        dx = self.x[1] - self.x[0]
        rho = [Q * (p-n+d) for n,p,d in zip(self.electrons,self.holes,self.doping)]
        # Interior control volumes match exactly the edge flux stencil.
        charge = sum(rho[1:-1]) * dx
        flux = self.eps * (self.field_edges[-1] - self.field_edges[0])
        scale = max(abs(v) for v in rho) * (self.x[-1]-self.x[0])
        return dict(iterations=self.iterations, normalized_residual=self.residual,
                    built_in=self.psi[-1]-self.psi[0],
                    peak_field=max(abs(e) for e in self.field_edges),
                    gauss_error=abs(charge-flux)/max(scale,1e-30),
                    integrated_charge=charge, boundary_flux=flux,
                    mass_action_error=max(abs(n*p/NI**2-1) for n,p in zip(self.electrons,self.holes)))


def solve_pn(nodes=513, na=1e22, nd=1e23, half_length=1.2e-6, tolerance=2e-10, max_iterations=100):
    """Damped Newton equilibrium Poisson, fixed 300 K and ni=NI.

    Dirichlet neutral contacts, abrupt PN at x=0, cell-averaged interface.
    Residual is volts-normalized stencil divided by 1+local |u|+charge.
    Model parameters fixed to avoid silently inconsistent temperature/ni.
    """
    positive(na=na, nd=nd, half_length=half_length, tolerance=tolerance)
    if not isinstance(nodes, int) or nodes < 33 or nodes > 8193 or nodes % 2 != 1:
        raise ValueError('odd node count from 33 to 8193 required')
    if not isinstance(max_iterations, int) or max_iterations < 1:
        raise ValueError('positive iteration limit required')
    if max(na,nd) > 1e24 or min(na,nd) < 1e20:
        raise ValueError('teaching doping range is 1e20..1e24 m^-3')
    vt = thermal()
    dep = depletion(na,nd)
    if half_length < 1.3 * max(dep['xp'],dep['xn']):
        raise ValueError('contacts too near estimated depletion region')
    dx = 2 * half_length / (nodes-1)
    x = [-half_length+i*dx for i in range(nodes)]
    doping = [-na if i<nodes//2 else nd if i>nodes//2 else (nd-na)/2 for i in range(nodes)]
    left, right = math.asinh(-na/(2*NI)), math.asinh(nd/(2*NI))
    u = []
    # Physical depletion approximation as initial guess, smooth charge solved below.
    xp,xn = dep['xp'],dep['xn']
    for xx in x:
        if xx < -xp: value=left
        elif xx < 0: value=left+Q*na*(xx+xp)**2/(2*EPS_SI*vt)
        elif xx < xn: value=right-Q*nd*(xn-xx)**2/(2*EPS_SI*vt)
        else: value=right
        u.append(value)
    u[0],u[-1] = left,right
    a = dx*dx*Q/(EPS_SI*vt)
    def state(v):
        n = [NI*math.exp(z) for z in v]
        p = [NI*math.exp(-z) for z in v]
        residual = [v[i-1]-2*v[i]+v[i+1]+a*(p[i]-n[i]+doping[i]) for i in range(1,nodes-1)]
        norm = max(abs(r)/(1+abs(v[i])+a*(n[i]+p[i]+abs(doping[i]))) for i,r in enumerate(residual,1))
        return n,p,residual,norm
    for iteration in range(max_iterations+1):
        n,p,res,norm = state(u)
        if norm < tolerance:
            psi = [vt*z for z in u]
            return Junction(x,psi,n,p,doping,[-(psi[i+1]-psi[i])/dx for i in range(nodes-1)],iteration,norm,vt,EPS_SI)
        if iteration == max_iterations:
            break
        diag = [-2-a*(n[i]+p[i]) for i in range(1,nodes-1)]
        step = tridiagonal([1.]*(nodes-3),diag,[1.]*(nodes-3),[-r for r in res])
        damping = min(1.,2./max(2.,max(abs(z) for z in step)))
        for _ in range(30):
            candidate = [left]+[u[i]+damping*step[i-1] for i in range(1,nodes-1)]+[right]
            if state(candidate)[3] < norm:
                u=candidate
                break
            damping/=2
        else:
            raise RuntimeError('Newton line search failed; no converged result')
    raise RuntimeError('Poisson did not converge within iteration limit')
