"""Twenty independent, JSON-emitting educational calculator examples."""
import argparse,json
from math import exp
from derivative_core import *
from hedgebench import paths

EXAMPLES={
 'payoff':lambda:{'call':payoff(120,100),'put':payoff(80,100,'put')},
 'forward':lambda:{'delivery_price':forward(100,1,.03,.01),'existing_long':forward(100,1,.03,.01,100)},
 'margin':lambda:margin_path(paths()['jump'],5),
 'basis':lambda:{'hedge_ratio':hedge_ratio([1,2,4,-1],[2,3,5,-2])},
 'parity':lambda:{'call_minus_put':bs_price(100,100,1,.03,.2)-bs_price(100,100,1,.03,.2,0,'put'),'replica':100-100*exp(-.03)},
 'spread':lambda:{'terminal_payoff':payoff(120,100)-payoff(120,110),'financed_cost':(bs_price(100,100,1,.03,.2)-bs_price(100,110,1,.03,.2))*exp(.03)},
 'binomial':lambda:{'european':binomial(100,100,1,.03,.2),'american_put':binomial(100,100,1,.03,.2,0,100,'put',True)},
 'bsm':lambda:{k:bs_price(100,100,1,.03,.2,0,k) for k in ('call','put')},
 'greeks':lambda:greeks(100,100,1,.03,.2),
 'iv':lambda:{'volatility':implied_vol(bs_price(100,100,1,.03,.25),100,100,1,.03)},
 'hedge':lambda:{k:v for k,v in hedge_path(paths()['whipsaw']).items() if k!='ledger'},
 'swap':lambda:{'receive_fixed_value':swap_value(100,.04,[.97,.94],[1,1],[.03,.035])},
 'monte-carlo':lambda:monte_carlo(100,100,1,.03,.2),
 'var':lambda:var_es([-5,0,5,10,40],.75),
 'normal':lambda:normal_risk(0,10,.95),
 'stress':lambda:{'exact':bs_price(80,100,1,.03,.4)-bs_price(100,100,1,.03,.2)},
 'netting':lambda:{'gross':max(10,0)+max(-7,0),'enforceable_net':max(10-7,0)},
 'cva':lambda:{'simplified_cva':cva([.97,.94],[10,12],[.01,.02],.6)},
 'cash':lambda:{'available':5,'required':12,'paid':5,'unfunded':7},
 'pde':lambda:(lambda g:{'residual':g['theta']+.03*100*g['delta']+.5*.2**2*100**2*g['gamma']-.03*bs_price(100,100,1,.03,.2)})(greeks(100,100,1,.03,.2))}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('name',nargs='?',choices=EXAMPLES);p.add_argument('--list',action='store_true');a=p.parse_args()
    if a.list:print('\n'.join(EXAMPLES))
    elif a.name:print(json.dumps(EXAMPLES[a.name](),indent=2,allow_nan=False))
    else:p.print_help()
