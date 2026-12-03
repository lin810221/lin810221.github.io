"""Small original offline calculations; run --list for available entry points."""
import argparse,json
from investment_core import *
COMMANDS={
'future':lambda:future(100, .05,10),'present':lambda:present(100,.05,10),'real':lambda:real_rate(.06,.03),'total-return':lambda:total_return(100,95,10,1),'geometric':lambda:geometric([.1,-.1]),'risk':lambda:sample_risk([.1,-.1,.05,-.02]),'tail':lambda:historical_tail([.1,-.1,.05,-.02],.75),'drawdown':lambda:drawdowns([.1,-.2,.25]),'bond':lambda:bond(1000,.04,.05,5),'gordon':lambda:gordon(3,.08,.02),'two-asset':lambda:two_asset(.6,.2,.08,.1),'minimum':lambda:min_variance(.2,.08,.1),'capm':lambda:capm(.02,1.2,.07),'currency':lambda:fx(.1,-.05),'fees':lambda:fee_path(100000,.05,.01,20),'rebalance':lambda:rebalance([700000,300000],[.6,.4],.001),'sharpe':lambda:sharpe([.03,-.02,.01,.04],.001),'mwr':lambda:irr([-100,0,121])}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('name',nargs='?',choices=sorted(COMMANDS));p.add_argument('--list',action='store_true');a=p.parse_args()
    if a.list:print('\n'.join(COMMANDS))
    elif a.name:print(json.dumps(COMMANDS[a.name](),indent=2,allow_nan=False))
    else:p.error('choose an example or --list')
