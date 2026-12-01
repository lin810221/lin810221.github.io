"""Original synthetic causal comparisons with explicit truth and estimand labels."""
from pathlib import Path
import argparse,csv,hashlib,itertools,json,math,platform,random,statistics
from causal_core import *


def population_law():
    return [{'x':x,'w':w,'mass':.25,'e':.15+.45*x+.10*w,'m0':10+4*x+2*w+.2*x*w,'tau':1+x+.5*w} for x,w in itertools.product((0,1),repeat=2)]


def cohort(n=2400,seed=20261201,randomized=False):
    if type(n) is not int or not 16<=n<=10000:raise ValueError('Bounded cohort size required')
    rng=random.Random(seed);rows=[]
    for i in range(n):
        x=int(rng.random()<.5);w=int(rng.random()<.5);e=.5 if randomized else .15+.45*x+.10*w;tau=1+x+.5*w;y0=10+4*x+2*w+.2*x*w+rng.gauss(0,1+.3*x);a=int(rng.random()<e)
        rows.append({'source':'randomized' if randomized else 'observational','id':i,'x':x,'w':w,'a':a,'y':y0+a*tau,'oracle_y0':y0,'oracle_y1':y0+tau,'oracle_tau':tau,'oracle_p':e})
    return rows


def in_sample_cells(rows):
    cells={}
    for key in itertools.product((0,1),repeat=2):
        group=[r for r in rows if (r['x'],r['w'])==key]
        cells[key]=(statistics.fmean(r['a'] for r in group),*[statistics.fmean(r['y'] for r in group if r['a']==a) for a in (0,1)])
    return [cells[(r['x'],r['w'])] for r in rows]


def frontdoor_law():
    joint={v:0.0 for v in itertools.product((0,1),repeat=3)}
    for u,a,m,y in itertools.product((0,1),repeat=4):
        pa=.2+.6*u;pm=.2+.6*a;py=.1+.5*m+.2*u;p=.5*(pa if a else 1-pa)*(pm if m else 1-pm)*(py if y else 1-py);joint[(a,m,y)]+=p
    return joint


def panel(drift=0,units_per_arm=32):
    rows=[]
    for g in (0,1):
        for unit in range(units_per_arm):
            for t in range(8):
                rows.append({'design':'parallel' if drift==0 else 'differential_trend','unit':g*units_per_arm+unit,'treated_group':g,'time':t,'post':int(t>=4),'outcome':10+3*g+.04*(unit-(units_per_arm-1)/2)+.4*t+drift*g*t+2*g*(t>=4),'oracle_effect':2})
    return rows


def panel_did(rows):
    means={(g,p):statistics.fmean(r['outcome'] for r in rows if r['treated_group']==g and r['post']==p) for g,p in itertools.product((0,1),repeat=2)}
    return did(means[(1,0)],means[(1,1)],means[(0,0)],means[(0,1)])


def staggered():
    rows=[]
    for g,start in [('early',1),('late',4),('never',99)]:
        for t in range(6):
            treated=int(t>=start);effect=(1+.5*(t-start)+(2 if g=='late' else 0)) if treated else 0
            rows.append({'group':g,'start':start,'time':t,'treated':treated,'outcome':10+({'early':2,'late':4,'never':0}[g])+.4*t+effect,'oracle_effect':effect})
    grand=statistics.fmean(r['treated'] for r in rows);d=[]
    for r in rows:
        gm=statistics.fmean(z['treated'] for z in rows if z['group']==r['group']);tm=statistics.fmean(z['treated'] for z in rows if z['time']==r['time']);d.append(r['treated']-gm-tm+grand)
    den=sum(v*v for v in d);beta=sum(v*r['outcome'] for v,r in zip(d,rows))/den
    for r,v in zip(rows,d):
        r['twfe_treated_weight']=v/den if r['treated'] else 0;r['group_time_att']=''
        if r['treated']:
            pre=r['start']-1;lookup={(z['group'],z['time']):z['outcome'] for z in rows};r['group_time_att']=did(lookup[(r['group'],pre)],r['outcome'],lookup[('never',pre)],lookup[('never',r['time'])])
    return rows,beta


def rd_data(half=200):
    return [{'running':(k+.5)/half,'treated':int(k>=0),'outcome':2+.8*((k+.5)/half)+(.2 if k<0 else 1.2)*((k+.5)/half)**2+1.5*(k>=0)} for k in range(-half,half)]


def iv_law(compliers=.55,direct=0):
    if not 0<compliers<=.8 or not math.isfinite(direct):raise ValueError('Supported complier fraction and direct effect required')
    types=[(.2,1,1,13,1),(.8-compliers,0,0,9,3),(compliers,0,1,11,2)]
    mean_y=[];mean_a=[]
    for z in (0,1):
        mean_a.append(sum(p*(a1 if z else a0) for p,a0,a1,y0,tau in types));mean_y.append(sum(p*(y0+(a1 if z else a0)*tau+direct*z) for p,a0,a1,y0,tau in types))
    first=mean_a[1]-mean_a[0];rf=mean_y[1]-mean_y[0]
    return {'complier_share':compliers,'direct_z_to_y':direct,'first_stage':first,'reduced_form':rf,'wald':wald(rf,first),'oracle_late':2,'oracle_population_ate':sum(p*tau for p,a0,a1,y0,tau in types)}


def execute(output):
    out=Path(output)
    if out.exists():raise FileExistsError('Choose a new output directory; existing analyses are never overwritten')
    out.mkdir(parents=True)
    def write_csv(name,rows):
        with (out/name).open('w',encoding='utf-8',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    def write_json(name,value):(out/name).write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    obs=cohort();rct=cohort(seed=20261202,randomized=True)
    # Estimators receive a separate observable-only copy, never oracle columns.
    observed=[{k:r[k] for k in ['id','x','w','a','y']} for r in obs];pred=crossfit_cells(observed)
    y=[r['y'] for r in observed];a=[r['a'] for r in observed];p=[r['p'] for r in pred];m0=[r['mu0'] for r in pred];m1=[r['mu1'] for r in pred];my=[r['mean_y'] for r in pred];scores=aipw_scores(y,a,p,m0,m1);aipw=score_summary(scores)
    law=population_law();ate=sum(r['mass']*r['tau'] for r in law);att=weighted_mean([r['tau'] for r in law],[r['mass']*r['e'] for r in law]);ato=weighted_mean([r['tau'] for r in law],[r['mass']*r['e']*(1-r['e']) for r in law])
    ps,cell0,cell1=map(list,zip(*in_sample_cells(observed)));matching=nearest_match_att(y,a,ps,caliper=.05)
    rct_y=[r['y'] for r in rct];rct_a=[r['a'] for r in rct];rct_se=difference_se(rct_y,rct_a)
    estimates=[]
    def add(method,target,value,truth=None,se=None):estimates.append({'method':method,'estimand':target,'estimate':value,'oracle_population_reference':'' if truth is None else truth,'se_iid_asymptotic':'' if se is None else se})
    add('naive_difference','observed arm association',difference(y,a));add('cell_gformula','ATE',gformula(cell0,cell1),ate);add('ipw_ht_crossfit','ATE',ipw(y,a,p,kind='ht'),ate);add('ipw_hajek_crossfit','ATE',ipw(y,a,p),ate);add('aipw_crossfit','ATE',aipw['estimate'],ate,aipw['se_iid_asymptotic']);add('ipw_att_crossfit','ATT',ipw(y,a,p,target='att'),att);add('overlap_hajek','ATO',ipw(y,a,p,target='overlap'),ato);add('plr_residual_slope','variance-weighted CATE; not general ATE',plr_slope(y,a,p,my),ato);add('nearest_tie_average','ATT of all matched treated',matching['estimate'],att);add('randomized_difference','ATE',difference(rct_y,rct_a),ate,rct_se)
    q=[r['mass'] for r in law];e=[r['e'] for r in law];true0=[r['m0'] for r in law];true1=[r['m0']+r['tau'] for r in law];dr=[]
    for good_p,good_m in [(1,1),(1,0),(0,1),(0,0)]:
        dr.append({'correct_propensity':good_p,'correct_outcome':good_m,'expected_aipw':dr_expectation(q,e,true0,true1,e if good_p else [.5]*4,true0 if good_m else [12]*4,true1 if good_m else [13]*4),'oracle_ate':ate})
    panels=panel()+panel(.3);st,beta=staggered();rd=rd_data();bandwidths=[]
    for h in [.15,.25,.4,.6,.9]:bandwidths.append(local_linear_jump([r['running'] for r in rd],[r['outcome'] for r in rd],bandwidth=h))
    iv=[iv_law(c,d) for c in [.55,.2,.05] for d in [0,.2]]
    sensitivity=[{'strength_ua':1+.2*i,'strength_uy':1+.2*i,'bias_factor':bias_factor(1+.2*i,1+.2*i),'adjusted_rr_from_2':2/bias_factor(1+.2*i,1+.2*i)} for i in range(21)]
    nuisance=[]
    for r,z,s in zip(observed,pred,scores):nuisance.append(dict(id=r['id'],fold=z['fold'],p_hat=z['p'],mu0_hat=z['mu0'],mu1_hat=z['mu1'],aipw_score=s,ate_weight=r['a']/z['p']+(1-r['a'])/(1-z['p'])))
    write_csv('cohort.csv',obs+rct);write_csv('nuisance.csv',nuisance);write_csv('estimates.csv',estimates);write_csv('double_robustness.csv',dr);write_csv('did_panel.csv',panels);write_csv('staggered.csv',st);write_csv('rd_data.csv',rd);write_csv('rd_bandwidth.csv',bandwidths);write_csv('iv_scenarios.csv',iv);write_csv('sensitivity.csv',sensitivity)
    weights=[r['a']/z['p']+(1-r['a'])/(1-z['p']) for r,z in zip(observed,pred)]
    balance={k:{'unweighted_smd':standardized_difference([r[k] for r in observed],a),'ipw_smd_fixed_reference_sd':standardized_difference([r[k] for r in observed],a,weights)} for k in ['x','w']}
    source=Path(__file__).parent
    summary={'provenance':'Original synthetic DGPs and exact probability laws; NOT real observations or evidence of a real policy effect','python':platform.python_version(),'observational_n':len(obs),'randomized_n':len(rct),'seed_observational':20261201,'seed_randomized':20261202,'fold_seed':101,'crossfit_folds':4,'population_ate':ate,'population_att':att,'population_ato':ato,'finite_observational_oracle_ate':statistics.fmean(r['oracle_tau'] for r in obs),'finite_observational_oracle_att':statistics.fmean(r['oracle_tau'] for r in obs if r['a']),'aipw':aipw,'estimates':estimates,'balance':balance,'propensity_min':min(p),'propensity_max':max(p),'ess_treated':effective_sample_size([wi for wi,t in zip(weights,a) if t]),'ess_control':effective_sample_size([wi for wi,t in zip(weights,a) if not t]),'double_robustness_expectations':dr,'did_parallel':panel_did(panel()),'did_differential_trend':panel_did(panel(.3)),'twfe_coefficient':beta,'staggered_treated_weight_sum':sum(r['twfe_treated_weight'] for r in st),'staggered_min_treated_weight':min(r['twfe_treated_weight'] for r in st),'staggered_group_time_max_truth_error':max(abs(r['group_time_att']-r['oracle_effect']) for r in st if r['treated']),'rd_bandwidth_estimates':bandwidths,'frontdoor':frontdoor_binary(frontdoor_law()),'e_value_rr2':e_value(2),'longitudinal_regime_risks':{f'{a0}{a1}':longitudinal_risk(a0,a1) for a0,a1 in itertools.product((0,1),repeat=2)},'source_hash_mode':'SHA256 of UTF-8 source with CRLF normalized to LF','source_sha256':{name:hashlib.sha256((source/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for name in ['causal_core.py','causalbench.py','run_models.py','test_examples.py']},'limits':['Oracle columns are excluded from all estimator inputs','Known simulated exchangeability is not a data test of real-world exchangeability','Cross-fitting uses finite pre-treatment cells, not trained forests or a neural network','AIPW intervals are iid asymptotic approximations, not finite-sample guarantees','PLR under heterogeneous effects targets a variance-weighted contrast rather than general ATE','Group-time DiD uses a balanced deterministic never-treated comparison, not a full modern DiD package','RD is local-linear point estimation with no robust bias-corrected interval','No formal weak-IV robust interval, TMLE, causal forest or real policy evaluation executed']}
    write_json('summary.json',summary);write_json('manifest.json',{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(out.iterdir())});return summary


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);args=p.parse_args();print(json.dumps(execute(args.output),ensure_ascii=False,indent=2,allow_nan=False))
