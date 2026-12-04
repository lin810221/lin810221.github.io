"""Twenty named offline calculations, each printing JSON with explicit inputs."""
import argparse,json
from rates_core import *
from bondbench import scenario
C=Curve([1,2,3,4,5],[.02,.024,.028,.031,.034])
EXAMPLES={
'daycount':lambda:dict(start='2026-01-01',end='2026-07-01',ACT365F=year_fraction('2026-01-01','2026-07-01')),
'accrued':lambda:dict(face=100,coupon=.04,frequency=2,elapsed=45,period=180,accrued=accrued(100,.04,2,45,180)),
'price':lambda:dict(face=100,coupon=.04,years=5,yield_annual=.05,price=price_yield(100,.04,5,.05)),
'yield':lambda:dict(price=95,face=100,coupon=.04,years=5,yield_annual=yield_to_maturity(95,100,.04,5)),
'duration':lambda:yield_risk(100,.04,5,.05),
'curve':lambda:dict(times=C.times,continuous_zeros=C.rates,discounts=[C.df(t) for t in C.times]),
'bootstrap':lambda:dict(recovered_zeros=bootstrap_par([par_coupon(C,n) for n in range(1,6)]).rates),
'forward':lambda:dict(start=1,end=2,**forward(C,1,2)),
'keyrates':lambda:dict(nodes=C.times,key_dv01=key_dv01(bond_flows(100,.04,5),C)),
'spread':lambda:dict(price=95,zspread_continuous=zspread(95,bond_flows(100,.04,5),C)),
'credit':lambda:dict(risk_neutral_hazard=.03,recovery=.4,recovery_timing='maturity only',**credit_zero(100,C,5,.03,.4)),
'repo':lambda:dict(collateral=100,haircut=.05,rate=.04,days=30,basis=365,**repo(100,.05,.04,30)),
'overnight':lambda:dict(rates=[.03,.032],calendar_days=[1,3],basis=360,**overnight([.03,.032],[1,3])),
'tips':lambda:dict(original_face=100,index_ratio=.98,indexed_principal=tips_principal(100,.98),maturity_redemption=tips_redemption(100,.98)),
'swap':lambda:dict(side='receive fixed annual, pay single-curve floating',**swap(C,5,.03)),
'multicurve':lambda:dict(discounts=[.97,.94],projected_forwards=[.04,.045],accruals=[1,1],**multicurve_swap([.97,.94],[.04,.045],[1,1],.04)),
'fra':lambda:dict(side='receive floating, pay fixed; paid at reset',settlement=fra_settlement(100,.05,.04,.5)),
'hedge':lambda:dict(position_dv01=.05,instrument_dv01=.02,signed_units=hedge_units(.05,.02)),
'matching':lambda:scenario('upward','cashflow_match','twist'),
'scenario':lambda:scenario('upward','duration_match','twist')}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('example',nargs='?',choices=list(EXAMPLES));p.add_argument('--list',action='store_true');a=p.parse_args()
    if a.list:print('\n'.join(EXAMPLES))
    elif a.example:print(json.dumps(EXAMPLES[a.example](),allow_nan=False,indent=2))
    else:p.error('choose one named example or --list')
