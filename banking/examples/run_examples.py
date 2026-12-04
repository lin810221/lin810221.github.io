"""Twenty optional examples. All data synthetic, no accounts or network."""
import argparse,json
from banking_core import *
def event(kind,amount=20,**kwargs):
    s=System();return s.execute(kind,amount,**kwargs)
EXAMPLES={
 'balance':lambda:System().snapshot(),
 'loan':lambda:event('loan',100),
 'repay':lambda:event('repay'),
 'interest':lambda:event('interest',3),
 'transfer':lambda:event('transfer',70),
 'cash':lambda:event('withdraw',20),
 'settlement':lambda:settlement([('A','B',100),('B','C',80),('C','A',60)]),
 'cb-loan':lambda:event('cb_loan',20,haircut=.1),
 'sale':lambda:event('sale',40,price=.8),
 'writeoff':lambda:event('writeoff',100),
 'ratios':lambda:System().banks['A'].metrics(),
 'lcr':lambda:lcr(30,100,90),
 'qe-bank':lambda:event('qe_bank'),
 'qe-nonbank':lambda:event('qe_nonbank'),
 'real-rate':lambda:{'exact':real_rate(.04,.03)},
 'money':lambda:aggregate(10,20,30,40,100),
 'inflation':lambda:{'rate':inflation(100,105)},
 'orderbook':lambda:execute_buy([(100,10),(101,20)],25),
 'insurance':lambda:insurance({'same-bank-all-accounts':3500000,'other-insured-bank':500000}),
 'stress':lambda:{k:v for k,v in stress(.1,.5,'mixed').items() if k not in ('events','initial','final')}}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('name',nargs='?',choices=EXAMPLES);p.add_argument('--list',action='store_true');a=p.parse_args()
    if a.list:print('\n'.join(EXAMPLES))
    elif a.name:print(json.dumps(EXAMPLES[a.name](),indent=2,allow_nan=False))
    else:p.print_help()
