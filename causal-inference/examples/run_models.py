"""Optional deterministic illustrations; explicit causal assumptions required."""
import argparse,json
from causal_core import *
from causalbench import population_law,frontdoor_law,iv_law,panel,panel_did,staggered,rd_data

Y=[1,3,2,4];A=[0,1,0,1];P=[.5]*4;M0=[1,1,2,2];M1=[3,3,4,4]

def rd():
    r=rd_data();return local_linear_jump([v['running'] for v in r],[v['outcome'] for v in r])

def did_examples():return {'parallel':panel_did(panel()),'nonparallel':panel_did(panel(.3))}

def staggered_example():
    rows,beta=staggered();return {'twfe':beta,'negative_treated_weights':[r for r in rows if r['twfe_treated_weight']<0]}

MODELS={
 'potential':lambda:{'y0':[1,2],'y1':[3,5],'ate':gformula([1,2],[3,5])},
 'dag':lambda:{'collider_unconditioned_separated':d_separated(['A','Y','C'],[('A','C'),('Y','C')],['A'],['Y']),'collider_conditioned_separated':d_separated(['A','Y','C'],[('A','C'),('Y','C')],['A'],['Y'],['C'])},
 'backdoor':lambda:backdoor_valid(['A','Y','X'],[('X','A'),('X','Y'),('A','Y')],'A','Y',['X']),
 'frontdoor':lambda:frontdoor_binary(frontdoor_law()),
 'randomization':lambda:randomization_test([0,0,0,1,1,1],[0,0,0,1,1,1]),
 'regression':lambda:least_squares([[1,0],[1,1],[1,2],[1,3]],[1,3,5,7]),
 'ipw':lambda:{'ht':ipw(Y,A,P,kind='ht'),'hajek':ipw(Y,A,P),'ess':effective_sample_size([1,1,2,2])},
 'matching':lambda:nearest_match_att(Y,A,[.2,.2,.8,.8]),
 'aipw':lambda:score_summary(aipw_scores(Y,A,P,M0,M1)),
 'did':did_examples,
 'staggered':staggered_example,
 'rd':rd,
 'iv':lambda:iv_law(),
 'longitudinal':lambda:{'00':longitudinal_risk(0,0),'11':longitudinal_risk(1,1)},
 'mediation':lambda:mediation_linear(2,1,3),
 'sensitivity':lambda:{'e_value_rr2':e_value(2),'bias_factor_3_3':bias_factor(3,3),'binary_bounds':binary_ate_bounds([1,0,1,0],[1,1,0,0])},
 'transport':lambda:{'source_ate':transport_effect([1,3],[.8,.2]),'target_ate':transport_effect([1,3],[.4,.6])},
 'policy':lambda:score_summary(policy_value_scores(Y,A,P,M0,M1,[0,1,0,1],cost=.5))
}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('model',nargs='?',choices=MODELS);p.add_argument('--list',action='store_true');a=p.parse_args()
    if not a.list and not a.model:p.error('Choose a model or --list')
    print(json.dumps(list(MODELS) if a.list else MODELS[a.model](),ensure_ascii=False,indent=2,allow_nan=False))
