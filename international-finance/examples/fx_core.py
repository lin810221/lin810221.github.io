"""Original teaching models. S is domestic currency per one foreign unit.

All rates are decimals. No market data, execution, calendar, credit or tax model.
"""
from __future__ import annotations

import math


def number(x, name="input", low=None, high=None):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x):
        raise ValueError(f"{name}: finite real number required")
    if low is not None and x < low or high is not None and x > high:
        raise ValueError(f"{name}: outside supported domain")
    return float(x)


def positive(x, name="input"):
    x = number(x, name)
    if x <= 0:
        raise ValueError(f"{name}: must be positive")
    return x


def rate(x):
    return number(x, "annual decimal rate", -1, 1)


def time(x):
    return number(x, "years", 0, 30)


def quote(bid, ask):
    bid, ask = positive(bid, "bid"), positive(ask, "ask")
    if bid > ask:
        raise ValueError("bid exceeds ask")
    return bid, ask


def inverse(bid, ask):
    bid, ask = quote(bid, ask)
    return 1 / ask, 1 / bid


def cross(bid_ab, ask_ab, bid_bc, ask_bc):
    b, a = quote(bid_ab, ask_ab)
    c, d = quote(bid_bc, ask_bc)
    return b * c, a * d


def divide_cross(bid_ab, ask_ab, bid_ac, ask_ac):
    b, a = quote(bid_ab, ask_ab)
    c, d = quote(bid_ac, ask_ac)
    return b / d, a / c


def convert(amount, bid, ask, direction="foreign_to_domestic", fee=0):
    amount, fee = number(amount, "amount", 0), number(fee, "fee", 0)
    bid, ask = quote(bid, ask)
    if direction == "foreign_to_domestic":
        gross = amount * bid
    elif direction == "domestic_to_foreign":
        gross = amount / ask
    else:
        raise ValueError("unknown conversion direction")
    if fee > gross:
        raise ValueError("output-currency fee exceeds proceeds")
    return gross - fee


def triangle(bid_ab, ask_ab, bid_bc, ask_bc, bid_ac, ask_ac):
    b, a = quote(bid_ab, ask_ab)
    c, d = quote(bid_bc, ask_bc)
    e, f = quote(bid_ac, ask_ac)
    return e / (a * d), b * c / f


def quote_returns(start, end):
    start, end = positive(start), positive(end)
    return end / start - 1, start / end - 1


def forward(spot, rd, rf, years, mode="continuous"):
    spot, rd, rf, years = positive(spot), rate(rd), rate(rf), time(years)
    if mode == "continuous":
        return spot * math.exp((rd - rf) * years)
    if mode != "simple" or min(1 + rd * years, 1 + rf * years) <= 0:
        raise ValueError("invalid compounding mode or accumulation factor")
    return spot * (1 + rd * years) / (1 + rf * years)


def parity_band(bid, ask, rd_lend, rd_borrow, rf_lend, rf_borrow, years):
    bid, ask = quote(bid, ask)
    rates = tuple(rate(r) for r in (rd_lend, rd_borrow, rf_lend, rf_borrow))
    dl, db, fl, fb = rates
    years = time(years)
    if dl > db or fl > fb or min(1 + r * years for r in rates) <= 0:
        raise ValueError("inconsistent funding or nonpositive accumulation")
    return bid * (1 + dl * years) / (1 + fb * years), ask * (1 + db * years) / (1 + fl * years)


def declared_basis(spot, fwd, rd, rf, years):
    spot, fwd, rd, rf = positive(spot), positive(fwd), rate(rd), rate(rf)
    years = positive(time(years))
    if 1 + rf * years <= 0:
        raise ValueError("nonpositive foreign accumulation")
    return ((fwd / spot) * (1 + rf * years) - 1) / years - rd


def covered_return(spot_ask, forward_bid, rf, years):
    spot_ask, forward_bid = positive(spot_ask), positive(forward_bid)
    rf, years = rate(rf), time(years)
    if 1 + rf * years <= 0:
        raise ValueError("nonpositive accumulation")
    return (1 + rf * years) * forward_bid / spot_ask - 1


def forward_value(spot, strike, rd, rf, remaining, notional=1, side="long"):
    spot, strike = positive(spot), positive(strike)
    rd, rf, remaining, notional = rate(rd), rate(rf), time(remaining), number(notional, "notional", 0)
    if side not in ("long", "short"):
        raise ValueError("side must be long or short")
    value = notional * (spot * math.exp(-rf * remaining) - strike * math.exp(-rd * remaining))
    return value if side == "long" else -value


def physical_export(receipts, hedge, strike, bid, ask):
    receipts, hedge = number(receipts, "receipts", 0), number(hedge, "hedge", 0)
    strike = positive(strike)
    bid, ask = quote(bid, ask)
    short = max(hedge - receipts, 0)
    prefund = short * ask
    net = hedge * strike + max(receipts - hedge, 0) * bid - prefund
    return net, prefund, short


def cash_settlement(hedge, strike, fixing, currency="domestic"):
    hedge, strike, fixing = number(hedge, "hedge", 0), positive(strike), positive(fixing)
    if currency not in ("domestic", "foreign"):
        raise ValueError("unknown settlement currency")
    value = hedge * (strike - fixing)
    return value if currency == "domestic" else value / fixing


def option_price(spot, strike, rd, rf, years, sigma, kind="put"):
    spot, strike, rd, rf = positive(spot), positive(strike), rate(rd), rate(rf)
    years, sigma = time(years), number(sigma, "annual volatility", 0, 3)
    if kind not in ("call", "put"):
        raise ValueError("kind must be call or put")
    sd, kd = spot * math.exp(-rf * years), strike * math.exp(-rd * years)
    if years == 0 or sigma == 0:
        return max(sd - kd, 0) if kind == "call" else max(kd - sd, 0)
    width = sigma * math.sqrt(years)
    d1 = (math.log(spot / strike) + (rd - rf + sigma * sigma / 2) * years) / width
    d2 = d1 - width
    cdf = lambda z: .5 * math.erfc(-z / math.sqrt(2))
    return sd * cdf(d1) - kd * cdf(d2) if kind == "call" else kd * cdf(-d2) - sd * cdf(-d1)


def relative_ppp(spot, pi_d, pi_f):
    spot, pi_d, pi_f = positive(spot), number(pi_d, "domestic inflation"), number(pi_f, "foreign inflation")
    if min(1 + pi_d, 1 + pi_f) <= 0:
        raise ValueError("nonpositive price ratio")
    return spot * (1 + pi_d) / (1 + pi_f)


def real_index(spot, base_spot, pd_ratio, pf_ratio):
    return 100 * positive(spot) / positive(base_spot) * positive(pf_ratio) / positive(pd_ratio)


def effective_index(spot_ratios, weights, pd_ratio=1, pf_ratios=None):
    if not spot_ratios or len(spot_ratios) != len(weights):
        raise ValueError("aligned nonempty basket required")
    ratios = [positive(x) for x in spot_ratios]
    weights = [number(w, "weight", 0, 1) for w in weights]
    if abs(sum(weights) - 1) > 1e-10:
        raise ValueError("weights must sum to one")
    pf_ratios = [1] * len(weights) if pf_ratios is None else pf_ratios
    if len(pf_ratios) != len(weights):
        raise ValueError("foreign price ratios must align")
    prices = [positive(x) for x in pf_ratios]
    neer = 100 * math.exp(-sum(w * math.log(s) for w, s in zip(weights, ratios)))
    reer = neer * positive(pd_ratio) / math.exp(sum(w * math.log(p) for w, p in zip(weights, prices)))
    return neer, reer


def domestic_return(foreign_return, start_spot, end_spot):
    foreign_return = number(foreign_return, "foreign return", -1)
    return (1 + foreign_return) * positive(end_spot) / positive(start_spot) - 1


def niip(foreign_assets, foreign_liabilities, spot, domestic_liabilities=0):
    a, l, d = [number(x, "position", 0) for x in (foreign_assets, foreign_liabilities, domestic_liabilities)]
    return (a - l) * positive(spot) - d


def reserve_months(usable_reserves, monthly_imports):
    return number(usable_reserves, "usable reserves", 0) / positive(monthly_imports, "monthly imports")


def bop_residual(current, capital, financial, errors):
    return number(current) + number(capital) - number(financial) + number(errors)


def evaluate(lab, x, y):
    """Same declared inputs as the local JavaScript teaching calculators."""
    number(x); number(y)
    if lab == "conversion": labels, values = ["sell foreign: domestic", "buy foreign: foreign"], [convert(x, y-.05, y+.05), convert(x, y-.05, y+.05, "domestic_to_foreign")]
    elif lab == "inverse": labels, values = ["inverse bid", "inverse ask"], inverse(x, x+y)
    elif lab == "cross": labels, values = ["cross bid", "cross ask"], cross(x-.05,x+.05,y-.001,y+.001)
    elif lab == "triangle": labels, values = ["A-B-C-A multiplier", "A-C-B-A multiplier"], triangle(29.95,30.05,y-.001,y+.001,x-.05,x+.05)
    elif lab == "cip": labels, values = ["simple forward", "continuous forward"], [forward(30,x/100, .01,y,"simple"),forward(30,x/100,.01,y)]
    elif lab == "band": labels, values = ["lower forward bound", "upper forward bound"], parity_band(29.95,30.05,x/100,(x+y)/100,.01,(1+y)/100,1)
    elif lab == "basis": labels, values = ["declared domestic-leg basis: bp", "simple forward without basis"], [declared_basis(30,x,y/100,.01,1)*10000,forward(30,y/100,.01,1,"simple")]
    elif lab == "forward": labels, values = ["long foreign PV: domestic", "short foreign PV: domestic"], [forward_value(x,30.6,.03,.01,y,100),forward_value(x,30.6,.03,.01,y,100,"short")]
    elif lab == "ppp": labels, values = ["relative PPP quote", "quote change: %"], [relative_ppp(30,x/100,y/100),(relative_ppp(30,x/100,y/100)/30-1)*100]
    elif lab == "real": labels, values = ["bilateral real depreciation index", "nominal quote change: %"], [real_index(x,30,1+y/100,1.02),(x/30-1)*100]
    elif lab == "effective": labels, values = ["home-strength NEER", "home-strength REER"], effective_index([x/30,1.05],[.6,.4],1+y/100,[1.02,1.04])
    elif lab == "return": labels, values = ["domestic total return: %", "FX-only return: %"], [domestic_return(y/100,30,x)*100,(x/30-1)*100]
    elif lab == "carry": labels, values = ["unhedged foreign deposit return: %", "covered return: %"], [domestic_return(y/100,30,x)*100,covered_return(30,forward(30,.03,y/100,1,"simple"),y/100,1)*100]
    elif lab == "delivery": labels, values = ["physical forward net domestic", "gross domestic prefunding", "foreign receipt shortfall"], physical_export(y,100,30.6,x-.05,x+.05)
    elif lab == "payoff": labels, values = ["put payoff: domestic", "cash forward payoff: domestic"], [100*max(y-x,0),cash_settlement(100,y,x)]
    elif lab == "option": labels, values = ["put premium: domestic per foreign", "call premium: domestic per foreign"], [option_price(x,30,.03,.01,1,y/100,"put"),option_price(x,30,.03,.01,1,y/100,"call")]
    elif lab == "niip": labels, values = ["NIIP: domestic", "FX valuation change: domestic"], [niip(100,y,x,200),(100-y)*(x-30)]
    elif lab == "reserves": labels, values = ["import cover: months", "usable reserves after specified payment"], [reserve_months(x,20),max(x-y,0)]
    else: raise ValueError("unknown lab")
    return {"labels": labels, "values": list(values)}
