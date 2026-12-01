"""Python reference calculations for independent browser causal teaching models."""
from pathlib import Path
import argparse,json,sys
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'causal-inference/examples'))
import causal_core as c
from causalbench import population_law,rd_data

def numeric(value):
    if isinstance(value,dict):return {k:numeric(v) for k,v in value.items() if not isinstance(v,str)}
    if isinstance(value,(tuple,list)):return [numeric(v) for v in value]
    return value

def vectors():
    rows=[]
    def add(name,args,value):rows.append(dict(name=name,args=args,expected=numeric(value)))
    for x,w in [([1,2,7],[1,2,1]),([-1,3],[0,2]),([2,2],[1,1])]:
        add('mean',[x,w],c.weighted_mean(x,w));add('ess',[w],c.effective_sample_size(w))
    add('ess',[[1e180,2e180,3e180]],c.effective_sample_size([1e180,2e180,3e180]))
    y=[1,2,4,6,3,5];a=[0,0,1,1,0,1];p=[.2,.3,.4,.6,.8,.5];m0=[1,2,2,3,3,4];m1=[2,4,4,6,5,7]
    add('difference',[y,a],c.difference(y,a));add('gformula',[m0,m1],c.gformula(m0,m1))
    for kind,target in [('ht','ate'),('hajek','ate'),('hajek','att'),('hajek','overlap')]:add('ipw',[y,a,p,kind,target],c.ipw(y,a,p,kind,target))
    add('aipw',[y,a,p,m0,m1],c.aipw_scores(y,a,p,m0,m1))
    for w in [None,[1,2,3,4,5,6]]:
        args=[y,a] if w is None else [y,a,w];add('smd',args,c.standardized_difference(*args))
    for values in [[0,0,0,0],[0,0,1,1]]:add('smd',[values,[0,0,1,1]],c.standardized_difference(values,[0,0,1,1]))
    law=population_law();q=[r['mass'] for r in law];e=[r['e'] for r in law];u0=[r['m0'] for r in law];u1=[r['m0']+r['tau'] for r in law]
    for goodp,goodm in [(True,True),(True,False),(False,True),(False,False)]:
        args=[q,e,u0,u1,e if goodp else [.5]*4,u0 if goodm else [10]*4,u1 if goodm else [10]*4];add('dr',args,c.dr_expectation(*args))
    for caliper in [0,.1,.5]:
        args=[[1,2,3,5,6],[0,0,1,1,1],[.2,.45,.2,.22,.8],caliper];add('nearest',args,c.nearest_match_att(*args))
    nodes=['A','B','Y','D']
    for edges in [[['A','B'],['B','Y'],['B','D']],[['B','A'],['B','Y'],['B','D']],[['A','B'],['Y','B'],['B','D']]]:
        for z in [[],['B'],['D']]:add('dsep',[nodes,edges,['A'],['Y'],z],c.d_separated(nodes,edges,['A'],['Y'],z))
    edges=[['X','A'],['X','Y'],['A','Y'],['A','M'],['M','Y']]
    for z in [[],['X'],['M'],['X','M']]:add('backdoor',[['X','A','M','Y'],edges,'A','Y',z],c.backdoor_valid(['X','A','M','Y'],edges,'A','Y',z))
    add('did',[10,14,8,10],c.did(10,14,8,10))
    for rf,fs in [(1,.5),(-1,.5),(.2,.05)]:add('wald',[rf,fs],c.wald(rf,fs))
    rd=rd_data();x=[r['running'] for r in rd];yy=[r['outcome'] for r in rd]
    for h in [.1,.15,.25,.4,.6,.9]:
        value=c.local_linear_jump(x,yy,0,h);value.pop('note',None);add('rd',[x,yy,0,h],value)
    for rr in [.5,1,2,4]:add('evalue',[rr],c.e_value(rr))
    for au,uy in [(1,1),(2,3),(4,4)]:add('biasFactor',[au,uy],c.bias_factor(au,uy))
    for yy,aa in [([0,1,0,1],[0,0,1,1]),([1,1,0,0],[0,0,1,1])]:add('bounds',[yy,aa],c.binary_ate_bounds(yy,aa))
    for a0 in [0,1]:
        for a1 in [0,1]:add('longitudinal',[a0,a1],c.longitudinal_risk(a0,a1))
    for args in [[2,1,3],[-1,2,.5]]:add('mediation',args,c.mediation_linear(*args))
    for masses in [[.5,.5],[1,0],[.2,.8]]:add('transport',[[1,3],masses],c.transport_effect([1,3],masses))
    for est,se in [(1,.2),(-2,.5),(0,0)]:add('interval',[est,se],c.normal_interval(est,se))
    return rows

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args();args.output.parent.mkdir(parents=True,exist_ok=True);result=vectors();args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(f'{len(result)} causal reference vectors')
