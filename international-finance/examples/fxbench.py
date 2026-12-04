"""FxBench: deterministic, original cash-settled export hedging laboratory.

Domestic D per foreign F. Synthetic prices, no probabilities or market forecast.
36 ex-ante policies; monthly margin with an explicit committed principal line.
Unfunded margin closes the forward immediately; unpaid close-out remains payable.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import platform
from pathlib import Path

import fx_core as m

S0, RD, RF, SIGMA = 30., .03, .01, .20
SPREAD, FWD_SPREAD, OPTION_SPREAD = .05, .08, .03
HEDGE, STRIKE = 100., 30.
FORWARD_STRIKE = m.forward(S0, RD, RF, 1) - FWD_SPREAD
LOAN_RATE, COLLATERAL_RATE, PAYABLE_RATE = .05, .02, .08
POLICIES = ("unhedged", "forward", "put")
SOURCES = ("fx_core.py", "fxbench.py", "run_examples.py", "test_fx.py", "requirements.txt")


def run_case(end_spot, receipts, policy, line=500., case="example"):
    end_spot, receipts = m.positive(end_spot), m.number(receipts, "receipts", 0)
    if end_spot <= SPREAD:
        raise ValueError("terminal spot must exceed the synthetic half-spread")
    line = m.number(line, "principal facility", 0)
    if policy not in POLICIES:
        raise ValueError("unknown ex-ante policy")
    cash = collateral = principal = debt = payable = 0.
    active = False
    closed_step = None
    state = "unhedged"
    rows = []
    total_unfunded = total_exit_cost = total_interest = 0.

    def draw(need):
        nonlocal cash, principal, debt
        amount = min(max(need-cash, 0), max(line-principal, 0))
        cash += amount; principal += amount; debt += amount
        return amount

    def repay():
        nonlocal cash, principal, debt
        amount = min(cash, debt)
        interest_paid = min(amount, max(debt-principal, 0))
        principal_paid = amount-interest_paid
        cash -= amount; debt -= amount; principal -= principal_paid
        if abs(principal) < 1e-10: principal = 0.
        if abs(debt) < 1e-10: debt = 0.
        return amount

    def mark(spot, tau):
        if not active: return 0.
        if policy == "forward":
            return m.forward_value(spot, FORWARD_STRIKE, RD, RF, tau, HEDGE, "short")
        return HEDGE*m.option_price(spot, STRIKE, RD, RF, tau, SIGMA, "put")

    initial_cost = initial_unfunded = 0.
    if policy == "forward":
        required = max(-m.forward_value(S0, FORWARD_STRIKE, RD, RF, 1, HEDGE, "short"),0)
        if required > line+1e-10:
            state = "not_opened"; initial_unfunded = required-line
        else:
            active = True; state = "active"
            draw(required); cash -= required; collateral += required
            initial_cost = -mark(S0,1)
    elif policy == "put":
        premium = HEDGE*(m.option_price(S0,STRIKE,RD,RF,1,SIGMA,"put")+OPTION_SPREAD)
        if premium > line+1e-10:
            state = "not_opened"; initial_unfunded = premium-line
        else:
            active = True; state = "active"
            draw(premium); cash -= premium
            initial_cost = premium-mark(S0,1)
    prev_mark = mark(S0,1)
    prev_wealth = cash+collateral+prev_mark-debt-payable
    total_unfunded += initial_unfunded

    def record(step, spot, mark_after, business=0., derivative_due=0., derivative_paid=0.,
               call=0., posted=0., unmet=0., released=0., new_draw=0., loan_paid=0.,
               interest=0., exit_cost=0., residual=0., due=0.):
        wealth = cash+collateral+mark_after-debt-payable
        rows.append(dict(case=case,step=step,years=step/12,spot=spot,policy=policy,status=state,
            active=active,cash=cash,collateral=collateral,loan_principal=principal,loan_debt=debt,
            trade_payable=payable,derivative_mark=mark_after,net_value=wealth,
            business_cash=business,derivative_cash_due=derivative_due,derivative_cash_paid=derivative_paid,
            margin_call=call,margin_posted=posted,unfunded_call=unmet,collateral_released=released,
            new_cash_draw=new_draw,loan_repayment=loan_paid,net_interest=interest,
            close_exit_cost=exit_cost,terminal_obligations_due=due,identity_residual=residual))

    record(0,S0,prev_mark,unmet=initial_unfunded,new_draw=principal)
    for step in range(1,13):
        t=step/12; tau=1-t
        spot = end_spot if step==12 else S0*math.exp(math.log(end_spot/S0)*t+.15*math.sin(math.pi*t))
        ci=cash*math.expm1(RD/12); co=collateral*math.expm1(COLLATERAL_RATE/12)
        di=debt*math.expm1(LOAN_RATE/12); pi=payable*math.expm1(PAYABLE_RATE/12)
        cash+=ci; collateral+=co; debt+=di; payable+=pi
        interest=ci+co-di-pi; total_interest+=interest
        revalued=mark(spot,tau)
        call=posted=unmet=released=new_draw=loan_paid=business=dc_due=dc_paid=exit_cost=due=0.
        if step<12 and active and policy=="forward":
            target=max(-revalued,0)
            if target>collateral:
                call=target-collateral
                new_draw=draw(call)
                posted=min(call,cash); cash-=posted; collateral+=posted
                unmet=call-posted
                if unmet>1e-8:
                    total_unfunded+=unmet
                    # Current ask closes a short-foreign forward; model mark is mid.
                    close_value=HEDGE*(FORWARD_STRIKE-(m.forward(spot,RD,RF,tau)+FWD_SPREAD))*math.exp(-RD*tau)
                    exit_cost=revalued-close_value; total_exit_cost+=exit_cost
                    cash+=collateral; released=collateral; collateral=0.
                    if close_value>=0: cash+=close_value
                    else:
                        due=-close_value; paid=min(cash,due); cash-=paid; payable+=due-paid
                    active=False; state="closed_on_shortfall"; closed_step=step
                    loan_paid=repay()
            else:
                released=collateral-target; collateral=target; cash+=released
                loan_paid=repay()
        if step==12:
            # Explicit toy timing: returned collateral and export receipts precede payment.
            released=collateral; cash+=collateral; collateral=0.
            business=receipts*(spot-SPREAD); cash+=business
            dc_due=revalued if active else 0.
            old_payable=payable
            due=max(-dc_due,0)+old_payable+debt
            if dc_due>=0:
                cash+=dc_due; dc_paid=dc_due
            else:
                paid=min(cash,-dc_due); cash-=paid; payable+=-dc_due-paid; dc_paid=-paid
            paid_old=min(cash,old_payable); cash-=paid_old; payable-=paid_old
            loan_paid=repay()
            active=False
            if state=="active": state="settled"
        current_mark=mark(spot,tau)
        wealth=cash+collateral+current_mark-debt-payable
        expected=interest+(revalued-prev_mark)+business-exit_cost
        residual=wealth-prev_wealth-expected
        record(step,spot,current_mark,business,dc_due,dc_paid,call,posted,unmet,released,
               new_draw,loan_paid,interest,exit_cost,residual,due)
        if abs(residual)>1e-7 or min(cash,collateral,principal,debt,payable)<-1e-8 or principal>line+1e-8:
            raise ArithmeticError("cash, facility or wealth identity failed")
        prev_wealth,prev_mark=wealth,current_mark
    result=dict(case=case,policy=policy,end_spot=end_spot,receipts=receipts,expected_receipts=100.,
        hedge=0. if policy=="unhedged" else HEDGE,line=line,status=state,closed_step=closed_step,
        initial_cost=initial_cost,total_unfunded=total_unfunded,total_exit_cost=total_exit_cost,
        net_interest=total_interest,cash=cash,loan_debt=debt,trade_payable=payable,
        net_value=cash-debt-payable,terminal_unpaid=debt+payable,
        max_identity_residual=max(abs(r['identity_residual']) for r in rows))
    return result,rows


def write_csv(path, rows):
    if not rows: raise ValueError("empty evidence table")
    with path.open("w",encoding="utf-8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\r\n")
        writer.writeheader();writer.writerows(rows)


def generate(output):
    output=Path(output)
    if output.exists() and any(output.iterdir()):
        raise FileExistsError("use a new or empty output directory; preserve original evidence")
    output.mkdir(parents=True,exist_ok=True)
    tables={}
    tables['quotes.csv']=[dict(operation=op,bid=b,ask=a) for op,(b,a) in [
        ('D/F',(29.95,30.05)),('F/D',m.inverse(29.95,30.05)),
        ('D/G',m.cross(29.95,30.05,1.099,1.101)),('G/F',m.divide_cross(29.95,30.05,32.9,33.1))]]
    tables['parity.csv']=[dict(rd=rd,rf=.01,years=t,mode=mode,spot=S0,forward=m.forward(S0,rd,.01,t,mode))
        for rd in (-.01,.03,.07) for t in (.25,.5,1.,2.) for mode in ('simple','continuous')]
    tables['basis.csv']=[]
    for b in (-.02,-.005,0,.005,.02):
        f=S0*(1+(RD+b))/(1+RF)
        tables['basis.csv'].append(dict(domestic_additive_basis=b,forward=f,recovered_basis=m.declared_basis(S0,f,RD,RF,1)))
    tables['forward_values.csv']=[dict(spot=s,remaining=t,strike=FORWARD_STRIKE,
        short_value=m.forward_value(s,FORWARD_STRIKE,RD,RF,t,HEDGE,'short')) for s in (24,27,30,36,45) for t in (0,.5,1)]
    tables['options.csv']=[dict(spot=s,strike=30,kind=k,years=1,sigma=SIGMA,premium=m.option_price(s,30,RD,RF,1,SIGMA,k))
        for s in (24,27,30,36,45) for k in ('call','put')]
    tables['deliveries.csv']=[]
    for a in (100,60,0):
        for s in (24,30,36,45):
            net,prefund,short=m.physical_export(a,100,FORWARD_STRIKE,s-SPREAD,s+SPREAD)
            tables['deliveries.csv'].append(dict(receipts=a,spot=s,hedge=100,strike=FORWARD_STRIKE,
                net_domestic=net,gross_prefunding=prefund,foreign_shortfall=short))
    results=[];ledger=[]
    for s in (24,30,36,45):
        for a in (100,60,0):
            for policy in POLICIES:
                result,rows=run_case(s,a,policy,500,f'FX{len(results)+1:02d}')
                results.append(result);ledger.extend(rows)
    tables['scenarios.csv']=results;tables['ledger.csv']=ledger
    tables['funding.csv']=[run_case(45,60,p,line,f'F{int(line)}-{p}')[0]
        for line in (0,100,300,500,1500) for p in POLICIES]
    tables['macro_scenarios.csv']=[dict(domestic_inflation=d,foreign_inflation=f,
        ppp_spot=m.relative_ppp(30,d,f),real_index_at_unchanged_spot=m.real_index(30,30,1+d,1+f))
        for d in (0,.03,.10) for f in (0,.02,.08)]
    for name,rows in tables.items(): write_csv(output/name,rows)
    summary=dict(schema='fxbench-v1',python=platform.python_version(),data_kind='original synthetic scenarios',
        quote='domestic per one foreign',compounding='continuous in case; simple explicitly labelled in parity tables',
        constants=dict(spot=S0,rd=RD,rf=RF,sigma=SIGMA,hedge=HEDGE,forward_strike=FORWARD_STRIKE,
            spot_half_spread=SPREAD,forward_half_spread=FWD_SPREAD,option_ask_spread=OPTION_SPREAD,
            loan_rate=LOAN_RATE,collateral_rate=COLLATERAL_RATE,payable_rate=PAYABLE_RATE,line=500),
        csv_rows={n:len(r) for n,r in tables.items()},results=results,
        source_sha256_lf={n:hashlib.sha256(Path(__file__).with_name(n).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for n in SOURCES})
    (output/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    manifest={n:hashlib.sha256((output/n).read_bytes()).hexdigest() for n in (*tables,'summary.json')}
    (output/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
    return summary


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,default=Path('reports/fxbench'))
    args=parser.parse_args();print(json.dumps(generate(args.output),ensure_ascii=False))
