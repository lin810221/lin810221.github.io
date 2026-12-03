"""Eighteen offline teaching entry points; amounts and rates are assumptions."""
import argparse,json
from corporate_core import *
COMMANDS={'npv':lambda:npv([-100,60,60],.1),'irr':lambda:irr([-100,60,60]),'mirr':lambda:mirr([-100,60,60],.08,.05),'annuity':lambda:equivalent_annuity(npv([-100,60,60],.1),.1,2),'fcff':lambda:fcff(100,20,40,10,.2),'fcfe':lambda:fcfe(60,20,40,10,5),'breakeven':lambda:break_even(100,10,6),'leverage':lambda:operating_leverage(1000,600,300),'capm':lambda:capm(.02,1.2,.05),'beta':lambda:relever_beta(unlever_beta(1.2,.5,.2),1,.2),'wacc':lambda:wacc(.10,.05,.4,.2),'issuance':lambda:issue_shares(100,200,10,.03),'apv':lambda:900+tax_shield_perpetuity(200,.2),'terminal':lambda:terminal(1000,.15,.2,.03,.15,.09),'dcf':lambda:dcf([50,60,70],.09,1000),'bridge':lambda:equity_bridge(1000,100,200,100,30,20,10),'multiples':lambda:multiple_value(100,10),'reverse':lambda:reverse_margin(2000,1000,.2,.025,.15,.09)}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('name',nargs='?',choices=sorted(COMMANDS));p.add_argument('--list',action='store_true');a=p.parse_args()
    if a.list:print('\n'.join(COMMANDS))
    elif a.name:print(json.dumps(COMMANDS[a.name](),allow_nan=False,indent=2))
    else:p.error('choose a calculation or --list')
