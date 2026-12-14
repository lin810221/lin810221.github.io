"""Transparent one-day risk models for finite daily decimal returns."""

import math
from statistics import NormalDist, fmean


def series(values, minimum=1):
    values = list(values)
    if len(values) < minimum or any(not math.isfinite(x) for x in values):
        raise ValueError('insufficient or nonfinite observations')
    return values


def confidence(level):
    if not 0 < level < 1:
        raise ValueError('confidence must be between zero and one')


def factor_ols(response, factor):
    y, x = series(response, 3), series(factor, 3)
    if len(x) != len(y):
        raise ValueError('aligned factor and returns required')
    mx, my = fmean(x), fmean(y)
    xx = math.fsum((v - mx)**2 for v in x)
    if xx == 0:
        raise ValueError('constant factor')
    beta = math.fsum((a - mx)*(b - my) for a, b in zip(x, y)) / xx
    alpha = my - beta*mx
    residuals = [b - alpha - beta*a for a, b in zip(x, y)]
    return alpha, beta, residuals


def ewma_update(variance, residual, decay=.94):
    if not (math.isfinite(variance) and variance > 0 and math.isfinite(residual) and 0 <= decay < 1):
        raise ValueError('positive variance, finite residual and valid decay required')
    return decay*variance + (1-decay)*residual**2


def garch_update(variance, residual, omega, alpha, beta):
    if not (all(map(math.isfinite, (variance, residual, omega, alpha, beta))) and variance > 0
            and omega > 0 and alpha >= 0 and beta >= 0 and alpha + beta < 1):
        raise ValueError('stationary GARCH parameter domain required')
    return omega + alpha*residual**2 + beta*variance


def fit_garch_grid(train):
    """Zero-mean Gaussian quasi-likelihood over an explicit variance-targeted grid."""
    train = series(train, 20)
    target = fmean(x*x for x in train)
    if target <= 0:
        raise ValueError('training variance must be positive')
    best = None
    for alpha in (.03, .07, .12, .20):
        for beta in (.65, .75, .85, .92):
            if alpha + beta >= 1:
                continue
            omega = (1-alpha-beta)*target
            variance = target
            score = 0.
            for r in train:
                score += math.log(variance) + r*r/variance
                variance = garch_update(variance, r, omega, alpha, beta)
            candidate = (score, omega, alpha, beta, variance)
            if best is None or candidate < best:
                best = candidate
    return best


def empirical_tail(losses, level):
    """Left quantile and quantile-integral ES, including fractional boundary mass."""
    confidence(level)
    ordered = sorted(series(losses))
    count = len(ordered)
    rank = math.ceil(level*count)
    mass = (1-level)*count
    weights = (min(1., mass-i)*loss for i, loss in enumerate(reversed(ordered)) if i < mass)
    return ordered[rank-1], math.fsum(weights)/mass


def normal_tail(mean_loss, sigma, level):
    confidence(level)
    if not math.isfinite(mean_loss) or not math.isfinite(sigma) or sigma < 0:
        raise ValueError('finite mean and nonnegative volatility required')
    z = NormalDist().inv_cdf(level)
    density = math.exp(-z*z/2)/math.sqrt(2*math.pi)
    return mean_loss + sigma*z, mean_loss + sigma*density/(1-level)


def pinball(loss, forecast, level):
    confidence(level)
    error = loss - forecast
    return error*(level - (error < 0))


def hit_diagnostics(losses, thresholds, level):
    """Strict hits, UC LR and first-order independence LR; no asymptotic p-values."""
    confidence(level)
    losses, thresholds = series(losses, 2), series(thresholds, 2)
    if len(losses) != len(thresholds):
        raise ValueError('one forecast per outcome required')
    hits = [int(x > q) for x, q in zip(losses, thresholds)]
    n, k = len(hits), sum(hits)
    def ll(zeros, ones, probability):
        return (ones*math.log(probability) if ones else 0.) + (zeros*math.log1p(-probability) if zeros else 0.)
    uc = max(0., 2*(ll(n-k, k, k/n) - ll(n-k, k, 1-level)))
    n00, n01, n10, n11 = [sum(a == i and b == j for a, b in zip(hits, hits[1:])) for i,j in ((0,0),(0,1),(1,0),(1,1))]
    independence = None
    if n00+n01 and n10+n11 and n01+n11 and n00+n10:
        iid = ll(n00+n10, n01+n11, (n01+n11)/(n-1))
        markov = ll(n00,n01,n01/(n00+n01)) + ll(n10,n11,n11/(n10+n11))
        independence = max(0., 2*(markov-iid))
    return dict(n=n, hits=k, hit_rate=k/n, transitions=[n00,n01,n10,n11], lr_uc=uc,
                lr_ind=independence, lr_cc=None if independence is None else uc+independence,
                pinball=fmean(pinball(x,q,level) for x,q in zip(losses,thresholds)))


def portfolio_volatility(weight, sigma_a, sigma_b, correlation):
    if not (0 <= weight <= 1 and 0 <= sigma_a < math.inf and 0 <= sigma_b < math.inf and -1 <= correlation <= 1):
        raise ValueError('invalid weights, volatilities or correlation')
    a, b = weight*sigma_a, (1-weight)*sigma_b
    return math.sqrt(max(0., a*a+b*b+2*a*b*correlation))


def expected_loss(pd, lgd, ead):
    if not (0 <= pd <= 1 and 0 <= lgd <= 1 and 0 <= ead < math.inf):
        raise ValueError('PD/LGD must be fractions and EAD nonnegative')
    return pd*lgd*ead


def stress(equity_shock, rate_change, fx_shock, cost_fraction):
    """Synthetic 55 equity / 35 bonds / 10 foreign cash, each marked in domestic units."""
    if not all(math.isfinite(x) for x in (equity_shock,rate_change,fx_shock,cost_fraction)) or min(equity_shock,fx_shock) < -1 or not 0 <= cost_fraction <= 1:
        raise ValueError('invalid scenario')
    parts = [-55*equity_shock, 35*(4*rate_change-10*rate_change**2), -10*fx_shock, 100*cost_fraction]
    return dict(equity=parts[0], bonds=parts[1], fx=parts[2], execution=parts[3], loss=math.fsum(parts))
