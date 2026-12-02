"""Optional independent teaching calculations; no bank, order or network calls."""
import argparse,json
from finance_core import *

COMMANDS={
 'snapshot':lambda:net_worth([80000,120000],[180000]),
 'budget':lambda:budget(50000,30000,5000,8000,5000),
 'compound':lambda:compound(100000,0,(1+.05)*(1-.01)-1,30),
 'present':lambda:annuity_pv(30000,.02,2),
 'inflation':lambda:real_rate(.03,.02),
 'goals':lambda:goal_contribution(120000,60000,0,12),
 'deposits':lambda:deposit_cover({'A':[1800000,1400000],'B':[500000]}),
 'emergency':lambda:runway(120000,30000,10000,30000),
 'loan':lambda:loan(120000,.12,12),
 'cost':lambda:borrowing_cost(97000,[110000/12]*12),
 'housing':lambda:housing(10000000,.3,.025,5,25000,0,.03),
 'insurance':lambda:insurance_gap(300000,10,0,1000000,0,500000),
 'tax':lambda:tax_net(1000000,2026),
 'returns':lambda:total_return(100,95,10,1),
 'allocation':lambda:two_asset(.5,.2,.2,0),
 'rebalance':lambda:rebalance([600000,400000],[.5,.5],200000),
 'retirement':lambda:{'early_loss':retirement(100,[-.2,.25],10),'late_loss':retirement(100,[.25,-.2],10)},
 'stress':lambda:stress_cash(80000,48000,28000,6000,8000,lost_months=3,shock=100000,shock_month=4,inflation=.02)
}
def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('name',nargs='?',choices=COMMANDS);parser.add_argument('--list',action='store_true');args=parser.parse_args()
    if args.list:print('\n'.join(COMMANDS));return
    if not args.name:parser.error('choose a calculator or --list')
    print(json.dumps(COMMANDS[args.name](),ensure_ascii=False,allow_nan=False,indent=2))
if __name__=='__main__':main()
