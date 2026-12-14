"""Event replay for original synthetic data. Money is integer cents, shares are integers."""

from dataclasses import dataclass
from fractions import Fraction
from statistics import mean, stdev
from math import sqrt


@dataclass(frozen=True)
class Bar:
    open: int
    close: int
    auction_volume: int


@dataclass(frozen=True)
class Action:
    symbol: str
    kind: str
    value: int


@dataclass(frozen=True)
class Session:
    date: str
    bars: dict
    universe: tuple
    actions: tuple = ()


@dataclass(frozen=True)
class Costs:
    commission_bp: int = 5
    half_spread_bp: int = 8
    impact_bp: int = 60
    participation_bp: int = 1500

    def __post_init__(self):
        if any(type(x) is not int or not 0 <= x <= 10000 for x in (
                self.commission_bp, self.half_spread_bp, self.impact_bp, self.participation_bp)):
            raise ValueError('cost and participation inputs are integer basis points from 0 to 10000')


def ceil_div(n, d):
    return (n + d - 1) // d


def quote_fill(bar, quantity, side, costs):
    """Price and fee for a feasible fill. Impact rises with the auction participation."""
    if side not in ('buy','sell') or quantity <= 0 or bar.open <= 0 or bar.auction_volume < quantity:
        raise ValueError('a positive fill must fit within the auction')
    bps = costs.half_spread_bp + ceil_div(costs.impact_bp * quantity, bar.auction_volume)
    shift = ceil_div(bar.open * bps, 10000)
    price = bar.open + shift if side == 'buy' else max(1, bar.open - shift)
    fee = ceil_div(price * quantity * costs.commission_bp, 10000)
    return price, fee


def fill(bar, requested, cash, held, costs):
    """One auction attempt. Buys cannot exceed cash and no order can go short."""
    if not requested or cash < 0 or held < 0:
        raise ValueError('nonzero order and nonnegative portfolio state required')
    if bar is None:
        return 0, 0, 0, 'no_auction'
    maximum = min(abs(requested), bar.auction_volume * costs.participation_bp // 10000)
    if not maximum:
        return 0, 0, 0, 'participation'
    if requested < 0:
        quantity = min(maximum, held)
        if not quantity:
            return 0, 0, 0, 'inventory'
        price, fee = quote_fill(bar, quantity, 'sell', costs)
        return -quantity, price, fee, 'filled' if quantity == -requested else 'partial'
    low, high = 0, maximum
    while low < high:
        quantity = (low + high + 1) // 2
        price, fee = quote_fill(bar, quantity, 'buy', costs)
        if quantity * price + fee <= cash:
            low = quantity
        else:
            high = quantity - 1
    if not low:
        return 0, 0, 0, 'cash'
    price, fee = quote_fill(bar, low, 'buy', costs)
    return low, price, fee, 'filled' if low == requested else 'partial'


def replay(sessions, *, start=0, end=None, lookbacks=None, strategy='momentum',
           initial_cash=2_000_000, costs=Costs(), rebalance=4):
    """Replay a contiguous window. History before start warms signals without trading."""
    if end is None:
        end = len(sessions)
    if not (0 <= start < end <= len(sessions) and initial_cash > 0 and rebalance > 0):
        raise ValueError('invalid replay window or capital')
    if strategy not in ('momentum','equal'):
        raise ValueError('unknown strategy')
    lookbacks = {start:8} if lookbacks is None else lookbacks
    if start not in lookbacks or any(not start <= k < end or type(v) is not int or v <= 0 for k,v in lookbacks.items()):
        raise ValueError('lookback schedule needs a positive value at the first session')
    cash = initial_cash
    held, marks, histories = {}, {}, {}
    pending, decisions, orders, actions, daily = [], [], [], [], []
    lookback = lookbacks[start]
    for step in range(end):
        session = sessions[step]
        before = cash
        action_cash = trade_cash = 0
        blocked = set()
        for event in session.actions:
            symbol, value = event.symbol, event.value
            old = held.get(symbol,0)
            delta = 0
            if event.kind == 'split':
                if value <= 1:
                    raise ValueError('only integer forward splits are supported')
                held[symbol] = old*value
                if symbol in marks:
                    marks[symbol] = max(1,marks[symbol]//value)
                histories[symbol] = [(t,p/value) for t,p in histories.get(symbol,[])]
                blocked.add(symbol)
            elif event.kind == 'dividend':
                if value < 0:
                    raise ValueError('cash distributions must be nonnegative')
                delta = old*value
                histories.pop(symbol,None)
                blocked.add(symbol)
            elif event.kind == 'delist':
                if value < 0:
                    raise ValueError('delisting recovery must be nonnegative')
                delta = old*value
                held[symbol] = 0
                histories.pop(symbol,None)
                marks.pop(symbol,None)
                blocked.add(symbol)
            else:
                raise ValueError('unknown corporate action')
            cash += delta
            action_cash += delta
            if step >= start:
                actions.append(dict(step=step,date=session.date,symbol=symbol,kind=event.kind,
                                    value=value,shares_before=old,shares_after=held.get(symbol,0),cash_delta=delta))
        for decided, symbol, quantity in sorted(pending,key=lambda row:(row[2]>0,row[1])):
            bar = session.bars.get(symbol)
            if symbol in blocked:
                filled,price,fee,status = 0,0,0,'corporate_action'
            else:
                filled,price,fee,status = fill(bar,quantity,cash,held.get(symbol,0),costs)
            delta = -filled*price-fee
            cash += delta
            trade_cash += delta
            held[symbol] = held.get(symbol,0)+filled
            ref = bar.open if bar is not None else None
            orders.append(dict(decision_step=decided,step=step,date=session.date,symbol=symbol,requested=quantity,
                               filled=filled,expired=quantity-filled,status=status,reference=ref,fill_price=price,
                               volume=bar.auction_volume if bar is not None else 0,fee=fee,slippage=filled*(price-ref) if filled else 0,
                               cash_delta=delta,cash_after=cash))
        pending = []
        for symbol,bar in session.bars.items():
            if bar.open <= 0 or bar.close <= 0 or bar.auction_volume < 0:
                raise ValueError('invalid bar')
            marks[symbol] = bar.close
            histories.setdefault(symbol,[]).append((step,Fraction(bar.close)))
        if step < start:
            continue
        market_value = sum(held[symbol]*marks[symbol] for symbol in held if held[symbol])
        nav = cash+market_value
        if min(cash,*held.values(),0)<0 or cash != before+action_cash+trade_cash:
            raise ArithmeticError('cash or position ledger failed')
        daily.append(dict(step=step,date=session.date,cash_open=before,action_cash=action_cash,trade_cash=trade_cash,
                          cash=cash,market_value=market_value,nav=nav,stale_positions=sum(q>0 and s not in session.bars for s,q in held.items()),
                          positions=';'.join(f'{s}:{held[s]}@{marks[s]}' for s in sorted(held) if held[s])))
        lookback = lookbacks.get(step,lookback)
        if (step-start)%rebalance or step+1>=end:
            continue
        eligible = [s for s in sorted(session.universe) if s in session.bars]
        scores = {}
        for symbol in eligible:
            history = histories[symbol]
            if len(history)>lookback and history[-lookback-1][0]==step-lookback:
                scores[symbol] = history[-1][1]/history[-lookback-1][1]-1
        if strategy == 'momentum':
            selected = sorted((s for s in scores if scores[s]>0),key=lambda symbol:(-scores[symbol],symbol))[:1]
        else:
            selected = eligible
        # Reserve 10% at the signal close. The actual auction is still cash constrained.
        target = {s:nav*9//(10*len(selected)*marks[s]) for s in selected}
        for symbol in sorted(set(held)|set(target)):
            quantity = target.get(symbol,0)-held.get(symbol,0)
            if quantity:
                pending.append((step,symbol,quantity))
        decisions.append(dict(step=step,date=session.date,lookback=lookback,selected=';'.join(selected),
                              scores=';'.join(f'{s}:{scores[s]}' for s in scores),orders=len(pending)))
    return dict(daily=daily,decisions=decisions,orders=orders,actions=actions)


def metrics(result, initial_cash):
    navs = [initial_cash]+[r['nav'] for r in result['daily']]
    changes = [b/a-1 for a,b in zip(navs,navs[1:]) if a>0]
    peak = initial_cash
    drawdown = 0.
    for nav in navs:
        peak = max(peak,nav)
        drawdown = min(drawdown,nav/peak-1)
    volatility = stdev(changes) if len(changes)>1 else 0.
    return dict(final_nav=navs[-1], total_return=navs[-1]/initial_cash-1, max_drawdown=drawdown,
                sharpe_zero_cash=mean(changes)/volatility*sqrt(252) if volatility else None,
                fees=sum(r['fee'] for r in result['orders']), slippage=sum(r['slippage'] for r in result['orders']),
                orders=len(result['orders']), filled_orders=sum(r['filled']!=0 for r in result['orders']),
                expired_shares=sum(abs(r['expired']) for r in result['orders']))
