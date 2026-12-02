"""Independent Python references for the educational browser calculations."""
from pathlib import Path
import argparse,json,sys
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'personal-finance/examples'))
import finance_core as f
def vectors():
    out=[]
    def add(name,fn,args):out.append({'name':name,'args':args,'expected':fn(*args)})
    for args in [([80000,120000],[180000]),([10],[20])]:add('netWorth',f.net_worth,args)
    for args in [(50000,30000,5000,8000,5000),(0,30000,0,0,0)]:add('budget',f.budget,args)
    for r in [0,.01,-.02]:
        for due in [False,True]:add('compound',f.compound,[100,10,r,24,due])
        add('goal',f.goal_contribution,[1000,100,r,24]);add('annuityPV',f.annuity_pv,[10,r,24])
    add('realRate',f.real_rate,[.03,.02]);add('effectiveRate',f.effective_rate,[.12,12])
    for j in [0,.02,.12]:
        for extra in [0,1000]:add('loan',f.loan,[120000,j,36,extra])
    for net in [120000,117000]:add('cost',f.borrowing_cost,[net,[r['payment'] for r in f.loan(120000,.12,12)['rows']]])
    for args in [(120000,30000,10000,30000),(10000,10000,20000,20000),(0,30000,0,0)]:add('runway',f.runway,args)
    add('deposits',f.deposit_cover,[{'A':[1800000,1400000],'B':[500000]}])
    for x in [0,610000,610001,1000000,1380000,2770000,5190000,6000000]:add('tax',f.tax_net,[x,2026])
    add('tax',f.tax_net,[1000000,2027]);add('totalReturn',f.total_return,[100,95,10,1])
    for rho in [-1,0,1]:add('twoAsset',f.two_asset,[.5,.2,.1,rho])
    for c in [0,50000,200000]:add('rebalance',f.rebalance,[[600000,400000],[.5,.5],c])
    add('insurance',f.insurance_gap,[300000,10,0,1000000,0,500000])
    for returns in [[-.2,.25],[.25,-.2],[0,0]]:add('retirement',f.retirement,[100,returns,10,.02])
    for growth in [-.02,0,.02]:add('housing',f.housing,[10000000,.3,.025,5,25000,growth,.03])
    for lost,shock in [(0,0),(3,0),(3,100000)]:add('stress',f.stress_cash,[80000,48000,28000,6000,8000,12,lost,shock,4,.02])
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.parent.mkdir(parents=True,exist_ok=True);v=vectors();a.output.write_text(json.dumps(v,allow_nan=False,indent=2)+'\n',encoding='utf-8');print(len(v),'finance browser fixtures')
