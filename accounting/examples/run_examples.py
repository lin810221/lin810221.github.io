"""Optional independent examples, with no network or external packages."""
import argparse,json
from accounting_core import *
from ledgerlab import case
COMMANDS={
'equation':lambda:{'assets':150000,'liabilities':50000,'equity':100000},
'journal':lambda:case()['journal'][:6],
'trial':lambda:[r for r in case()['trial'] if r['period']==1],
'closing':lambda:case()['closing_balances'],
'prepaid':lambda:{'paid':120000,'expense':60000,'remaining':60000},
'statements':lambda:case()['statements'],
'cash':lambda:case()['bridge'],
'revenue':lambda:revenue_allocation(1000,[800,400]),
'allowance':lambda:allowance_adjustment(286000,.03,-1000),
'inventory':lambda:{method:inventory([(100,10),(100,14)],120,method) for method in ['fifo','average']},
'nrv':lambda:nrv(100,110,5,15),
'depreciation':lambda:straight_line(240000,0,5),
'impairment':lambda:impairment(100000,70000,80000),
'debt':lambda:amortized_debt(95000,.06,5000),
'lease':lambda:lease_pv(10000,.05,3),
'dupont':lambda:dupont(100,1000,500,250),
'cycle':lambda:cash_cycle(100,1000,120,600,80,640),
'elimination':lambda:consolidated_inventory(150,100,.4)
}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('name',nargs='?',choices=COMMANDS);p.add_argument('--list',action='store_true');a=p.parse_args()
    if a.list:print('\n'.join(COMMANDS))
    elif a.name:print(json.dumps(COMMANDS[a.name](),indent=2,allow_nan=False))
    else:p.error('choose an example or --list')
