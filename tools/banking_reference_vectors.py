"""Independent Python arithmetic and bank-ledger references for JavaScript labs."""
from pathlib import Path
import argparse,json,sys
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'banking/examples'))
from banking_core import *
def evaluate(ident,x,y):
    s=System()
    if ident=='money':return list(aggregate(x,20,30,40,y).values())
    if ident=='balance':
        a=280+x;e=a-y-40;return[a,y+40,e,ratio(e,a)]
    if ident=='loan':
        s.execute('loan',x);paid=0
        try:s.execute('transfer',y);paid=y
        except ValueError:pass
        return[s.banks['A'].loans,s.banks['A'].deposits,s.banks['A'].reserves,paid,y-paid]
    if ident=='repay':
        s.execute('repay',x);s.execute('writeoff',y);b=s.banks['A'];return[b.loans,b.deposits,b.equity,s.aggregates()['reserves']]
    if ident=='interest':
        s.execute('interest',x);s.execute('dividend',y);b=s.banks['A'];return[b.deposits-580,b.equity-80,b.loans]
    if ident=='transfer':
        if y:s.execute('cb_loan',y)
        paid=0
        try:s.execute('transfer',x);paid=x
        except ValueError:pass
        return[s.banks['A'].reserves,s.banks['B'].reserves,s.aggregates()['reserves'],paid,x-paid]
    if ident=='cash':
        s.execute('withdraw',x);s.execute('cash_deposit',y);a=s.aggregates();return[a[k] for k in ('currency','deposits','reserves','broad','base')]
    if ident=='net':
        v=settlement([('A','B',x),('B','C',y),('C','A',60)]);return[v['gross'],v['net_debits'],*[v['net'][k] for k in ('A','B','C')]]
    if ident=='collateral':return[x*(1-y/100),45/(1-y/100) if y<100 else None]
    if ident=='loss':
        s.execute('writeoff',x);b=s.banks['A'];return[b.equity,b.deposits,b.reserves,100*y/100*.6]
    if ident=='duration':return[duration_change(100,90,y,1,x/10000)]
    if ident=='nim':return[x-y,ratio(x-y,600)]
    if ident=='returns':return[ratio(x,600),ratio(x,y),ratio(600,y)]
    if ident=='rwa':
        r=420+x+180*y/100;return[r,ratio(80,r),ratio(80,700+x)]
    if ident=='lcr':
        v=lcr(30,x,y);return[v['net_outflows'],v['ratio'],min(y,.75*x)]
    if ident=='qe':
        r=s.execute('qe_bank' if y==0 else 'qe_nonbank',x);return[r[k] for k in ('delta_base','delta_deposits','reserves','broad')]
    if ident=='real':return[real_rate(x/100,y/100),(x-y)/100]
    if ident=='orderbook':return list(execute_buy([(100,10),(y,20)],x).values())
    if ident=='insurance':
        v=insurance({'A':x*10000,'B':y*10000});return[v['covered']/10000,v['excess']/10000]
    raise ValueError('unknown lab')
def vectors():
    cases={'money':[(0,0),(10,100),(100,300)],'balance':[(0,900),(420,580),(600,0)],'loan':[(0,0),(100,70),(300,200)],'repay':[(0,0),(20,100),(200,200)],'interest':[(0,0),(3,2),(20,30)],'transfer':[(0,0),(150,20),(200,100),(250,100)],'cash':[(0,50),(20,10),(100,50)],'net':[(0,0),(100,80),(200,200)],'collateral':[(100,10),(0,0),(200,100)],'loss':[(0,0),(100,2),(420,30)],'duration':[(-300,10),(100,5),(300,0)],'nim':[(0,40),(30,12),(60,0)],'returns':[(-20,0),(6,60),(20,100)],'rwa':[(0,0),(100,20),(300,100)],'lcr':[(0,0),(100,90),(200,200),(100,0)],'qe':[(0,0),(20,0),(20,1),(150,1)],'real':[(-5,15),(4,3),(15,-5)],'orderbook':[(0,100),(25,101),(50,110)],'insurance':[(0,0),(350,50),(600,600)]}
    return [dict(id=k,x=x,y=y,values=evaluate(k,x,y)) for k,rows in cases.items() for x,y in rows]
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',default='.qa/banking-reference-vectors.json');a=p.parse_args();out=R/a.output;out.parent.mkdir(exist_ok=True,parents=True);v=vectors();out.write_text(json.dumps(v,indent=2,allow_nan=False)+'\n',encoding='utf-8');print(len(v),'independent Python reference vectors')
