"""Original bounded teaching estimators. Assumptions are inputs, not inferred facts.

No third-party packages. Graph algorithms operate on a declared DAG; numerical
estimators reject invalid support rather than silently clipping probabilities.
"""
import itertools,math,random,statistics


def finite(values,minimum=1,maximum=20000):
    x=[float(v) for v in values]
    if not minimum<=len(x)<=maximum or any(not math.isfinite(v) for v in x):raise ValueError('Bounded finite data required')
    return x


def binary(values):
    x=finite(values)
    if any(v not in (0,1) for v in x):raise ValueError('Binary values required')
    return x


def probability(values):
    x=finite(values)
    if any(not 0<v<1 for v in x):raise ValueError('Strict positivity required; no implicit clipping')
    return x


def aligned(*vectors):
    if not vectors or len({len(v) for v in vectors})!=1:raise ValueError('Aligned vectors required')


def weighted_mean(x,w=None):
    x=finite(x);w=[1.0]*len(x) if w is None else finite(w);aligned(x,w)
    if min(w)<0 or math.fsum(w)<=0:raise ValueError('Nonnegative weights with positive total required')
    return math.fsum(a*b for a,b in zip(x,w))/math.fsum(w)


def effective_sample_size(w):
    w=finite(w)
    if min(w)<0 or max(w)<=0:raise ValueError('Nonnegative nonzero weights required')
    scale=max(w);v=[a/scale for a in w]
    return math.fsum(v)**2/math.fsum(a*a for a in v)


def difference(y,a):
    y=finite(y);a=binary(a);aligned(y,a)
    return weighted_mean([v for v,t in zip(y,a) if t])-weighted_mean([v for v,t in zip(y,a) if not t])


def normal_interval(estimate,se,z=1.959963984540054):
    if not all(math.isfinite(v) for v in [estimate,se,z]) or se<0 or z<=0:raise ValueError('Finite estimate and nonnegative SE required')
    return [estimate-z*se,estimate+z*se]


def difference_se(y,a):
    y=finite(y);a=binary(a);aligned(y,a)
    g=[[v for v,t in zip(y,a) if t==j] for j in (0,1)]
    if min(map(len,g))<2:raise ValueError('At least two observations per arm required')
    return math.sqrt(sum(statistics.variance(v)/len(v) for v in g))


def gformula(mu0,mu1,w=None):
    mu0=finite(mu0);mu1=finite(mu1);aligned(mu0,mu1)
    return weighted_mean([b-a for a,b in zip(mu0,mu1)],w)


def ipw(y,a,p,kind='hajek',target='ate'):
    y=finite(y);a=binary(a);p=probability(p);aligned(y,a,p)
    if kind not in ['ht','hajek'] or target not in ['ate','att','overlap']:raise ValueError('Unknown estimator or target')
    if kind=='ht' and target!='ate':raise ValueError('This HT implementation targets ATE only')
    if target=='ate':wt=[t/e for t,e in zip(a,p)];wc=[(1-t)/(1-e) for t,e in zip(a,p)]
    elif target=='att':wt=list(a);wc=[(1-t)*e/(1-e) for t,e in zip(a,p)]
    else:wt=[t*(1-e) for t,e in zip(a,p)];wc=[(1-t)*e for t,e in zip(a,p)]
    if kind=='ht':return math.fsum(v*(u-w) for v,u,w in zip(y,wt,wc))/len(y)
    return weighted_mean(y,wt)-weighted_mean(y,wc)


def aipw_scores(y,a,p,mu0,mu1):
    y=finite(y);a=binary(a);p=probability(p);mu0=finite(mu0);mu1=finite(mu1);aligned(y,a,p,mu0,mu1)
    return [m1-m0+t*(v-m1)/e-(1-t)*(v-m0)/(1-e) for v,t,e,m0,m1 in zip(y,a,p,mu0,mu1)]


def score_summary(scores):
    s=finite(scores,minimum=2);estimate=statistics.fmean(s);se=statistics.stdev(s)/math.sqrt(len(s))
    return {'estimate':estimate,'se_iid_asymptotic':se,'normal_95_interval':normal_interval(estimate,se)}


def dr_expectation(q,e,m0,m1,p,u0,u1):
    q=finite(q);e=probability(e);m0=finite(m0);m1=finite(m1);p=probability(p);u0=finite(u0);u1=finite(u1);aligned(q,e,m0,m1,p,u0,u1)
    if min(q)<0 or abs(math.fsum(q)-1)>1e-10:raise ValueError('Population masses must sum to one')
    return math.fsum(w*(v1-v0+t/f*(b-v1)-(1-t)/(1-f)*(a-v0)) for w,t,a,b,f,v0,v1 in zip(q,e,m0,m1,p,u0,u1))


def standardized_difference(x,a,w=None):
    x=finite(x);a=binary(a);aligned(x,a);w=[1.0]*len(x) if w is None else finite(w);aligned(x,w)
    g=[[v for v,t in zip(x,a) if t==j] for j in (0,1)]
    if min(map(len,g))<2:raise ValueError('Two observations per arm required')
    sd=math.sqrt((statistics.variance(g[0])+statistics.variance(g[1]))/2)
    d=weighted_mean(x,[wi*t for wi,t in zip(w,a)])-weighted_mean(x,[wi*(1-t) for wi,t in zip(w,a)])
    return d/sd if sd>0 else (0.0 if abs(d)<1e-14 else None)


def nearest_match_att(y,a,score,caliper=.1):
    """With replacement, average all equidistant nearest controls; no naive SE."""
    y=finite(y);a=binary(a);score=probability(score);aligned(y,a,score)
    if not math.isfinite(caliper) or caliper<0:raise ValueError('Nonnegative caliper required')
    controls=[i for i,t in enumerate(a) if not t];treated=[i for i,t in enumerate(a) if t]
    if not controls or not treated or len(controls)*len(treated)>10000000:raise ValueError('Supported two-arm design required')
    effects=[];reuse={i:0.0 for i in controls}
    for i in treated:
        distance=min(abs(score[i]-score[j]) for j in controls)
        if distance>caliper+1e-12:continue
        ties=[j for j in controls if abs(abs(score[i]-score[j])-distance)<1e-12]
        effects.append(y[i]-statistics.fmean(y[j] for j in ties))
        for j in ties:reuse[j]+=1/len(ties)
    if not effects:raise ValueError('No treated unit matched within caliper')
    return {'estimate':statistics.fmean(effects),'matched_treated':len(effects),'all_treated':len(treated),'matched_fraction':len(effects)/len(treated),'control_weights':[reuse[i] for i in controls],'scope':'ATT of retained treated units; controls reused, no independent-pairs standard error'}


def graph(nodes,edges):
    nodes=list(nodes);edges=[tuple(e) for e in edges]
    if not 1<=len(nodes)<=16 or len(nodes)!=len(set(nodes)) or any(not isinstance(n,str) or not n for n in nodes):raise ValueError('Unique bounded named nodes required')
    if len(edges)!=len(set(edges)) or any(len(e)!=2 or e[0] not in nodes or e[1] not in nodes or e[0]==e[1] for e in edges):raise ValueError('Invalid edge')
    parents={n:set() for n in nodes};children={n:set() for n in nodes}
    for a,b in edges:parents[b].add(a);children[a].add(b)
    remaining=set(nodes);seen=set()
    while remaining:
        ready={n for n in remaining if parents[n]<=seen}
        if not ready:raise ValueError('Directed cycle; a DAG is required')
        seen|=ready;remaining-=ready
    return parents,children


def d_separated(nodes,edges,x,y,conditioned=()):
    nodes=list(nodes);edges=list(edges)
    parents,_=graph(nodes,edges);x=set(x);y=set(y);z=set(conditioned)
    if not x or not y or not (x|y|z)<=set(nodes) or x&y or (x|y)&z:raise ValueError('Disjoint valid query sets required')
    ancestors=x|y|z;todo=list(ancestors)
    while todo:
        for p in parents[todo.pop()]-ancestors:ancestors.add(p);todo.append(p)
    undirected={n:set() for n in ancestors}
    for n in ancestors:
        ps=parents[n]&ancestors
        for p in ps:undirected[n].add(p);undirected[p].add(n)
        for a,b in itertools.combinations(ps,2):undirected[a].add(b);undirected[b].add(a)
    reached=set(x);todo=list(x)
    while todo:
        for n in undirected[todo.pop()]-z-reached:reached.add(n);todo.append(n)
    return not bool(reached&y)


def backdoor_valid(nodes,edges,treatment,outcome,adjust=()):
    nodes=list(nodes);edges=list(edges)
    _,children=graph(nodes,edges);z=set(adjust)
    if treatment not in children or outcome not in children or treatment==outcome or not z<=set(nodes) or z&{treatment,outcome}:raise ValueError('Invalid backdoor query')
    descendants=set();todo=list(children[treatment])
    while todo:
        n=todo.pop()
        if n not in descendants:descendants.add(n);todo.extend(children[n])
    if z&descendants:return False
    return d_separated(nodes,[(a,b) for a,b in edges if a!=treatment],[treatment],[outcome],z)


def frontdoor_binary(joint):
    if set(joint)!={tuple(v) for v in itertools.product((0,1),repeat=3)}:raise ValueError('Complete binary (A,M,Y) probability table required')
    masses=finite(joint.values())
    if min(masses)<0 or abs(sum(masses)-1)>1e-9:raise ValueError('Invalid joint probability')
    pa={a:sum(p for (aa,m,y),p in joint.items() if aa==a) for a in (0,1)}
    if min(pa.values())<=0:raise ValueError('Treatment support missing')
    risks=[]
    for a in (0,1):
        total=0.0
        for m in (0,1):
            pam=sum(p for (aa,mm,y),p in joint.items() if aa==a and mm==m)
            inner=0.0
            for aa in (0,1):
                den=sum(p for (a0,m0,y),p in joint.items() if a0==aa and m0==m)
                if den<=0:raise ValueError('Mediator-treatment support missing')
                inner+=joint[(aa,m,1)]/den*pa[aa]
            total+=pam/pa[a]*inner
        risks.append(total)
    return {'risk0':risks[0],'risk1':risks[1],'difference':risks[1]-risks[0]}


def least_squares(x,y,w=None):
    """Reorthogonalized modified Gram-Schmidt QR; robust HC1 for WLS scores.

    Small bounded full-rank design; HC1 is not a cluster or IV covariance.
    """
    y=finite(y,minimum=2);x=[finite(row,maximum=12) for row in x];aligned(x,y);n=len(y);p=len(x[0]);w=[1.0]*n if w is None else finite(w);aligned(y,w)
    if any(len(row)!=p for row in x) or n<=p or min(w)<0 or sum(v>0 for v in w)<=p:raise ValueError('Overdetermined aligned design required')
    cols=[[math.sqrt(wi)*row[j] for row,wi in zip(x,w)] for j in range(p)];q=[];r=[[0.0]*p for _ in range(p)]
    for j,col in enumerate(cols):
        v=list(col);scale=math.sqrt(math.fsum(a*a for a in col))
        for _ in range(2):
            for i,qi in enumerate(q):
                proj=math.fsum(a*b for a,b in zip(qi,v));r[i][j]+=proj;v=[a-proj*b for a,b in zip(v,qi)]
        norm=math.sqrt(math.fsum(a*a for a in v))
        if norm<=1e-11*max(1,scale):raise ValueError('Rank deficient or numerically unsupported design')
        r[j][j]=norm;q.append([a/norm for a in v])
    def solve(rhs):
        b=[0.0]*p
        for j in range(p-1,-1,-1):b[j]=(rhs[j]-math.fsum(r[j][k]*b[k] for k in range(j+1,p)))/r[j][j]
        return b
    b=solve([math.fsum(a*math.sqrt(wi)*v for a,wi,v in zip(col,w,y)) for col in q]);fitted=[math.fsum(a*c for a,c in zip(row,b)) for row in x];res=[v-f for v,f in zip(y,fitted)]
    invcols=[solve([float(i==j) for i in range(p)]) for j in range(p)];rinv=[[invcols[j][i] for j in range(p)] for i in range(p)];bread=[[sum(rinv[i][k]*rinv[j][k] for k in range(p)) for j in range(p)] for i in range(p)]
    meat=[[math.fsum(wi*wi*e*e*row[i]*row[j] for row,wi,e in zip(x,w,res)) for j in range(p)] for i in range(p)]
    positive_rows=sum(v>0 for v in w)
    cov=[[positive_rows/(positive_rows-p)*sum(bread[i][k]*meat[k][l]*bread[l][j] for k in range(p) for l in range(p)) for j in range(p)] for i in range(p)]
    return {'coefficients':b,'fitted':fitted,'residuals':res,'hc1_covariance':cov,'rank':p,'rows':n}


def two_stage_least_squares(z,x,y):
    z=[list(v) for v in z];x=[list(v) for v in x];y=finite(y);aligned(z,x,y)
    if not x or len(z[0])<len(x[0]):raise ValueError('Underidentified design')
    projected=[least_squares(z,[row[j] for row in x])['fitted'] for j in range(len(x[0]))]
    fit=least_squares(list(map(list,zip(*projected))),y)
    return {'coefficients':fit['coefficients'],'note':'Point estimates only; ordinary second-stage OLS covariance is NOT IV covariance'}


def did(t_pre,t_post,c_pre,c_post):
    values=finite([t_pre,t_post,c_pre,c_post]);return values[1]-values[0]-(values[3]-values[2])


def local_linear_jump(x,y,cutoff=0,bandwidth=.5):
    x=finite(x);y=finite(y);aligned(x,y)
    if not math.isfinite(cutoff) or not math.isfinite(bandwidth) or bandwidth<=0:raise ValueError('Positive bandwidth required')
    fits=[];counts=[]
    for side in (0,1):
        chosen=[(v-cutoff,u) for v,u in zip(x,y) if abs(v-cutoff)<bandwidth and int(v>=cutoff)==side]
        design=[[1,v] for v,u in chosen];response=[u for v,u in chosen];weights=[1-abs(v)/bandwidth for v,u in chosen]
        fit=least_squares(design,response,weights);fits.append(fit['coefficients']);counts.append(len(chosen))
    return {'jump':fits[1][0]-fits[0][0],'left_intercept':fits[0][0],'right_intercept':fits[1][0],'left_n':counts[0],'right_n':counts[1],'bandwidth':bandwidth,'note':'Local linear point estimate, not robust bias-corrected RD inference'}


def wald(reduced_form,first_stage,min_stage=1e-8):
    if not all(math.isfinite(v) for v in [reduced_form,first_stage,min_stage]) or min_stage<=0 or abs(first_stage)<min_stage:raise ValueError('Unsupported weak or zero first-stage denominator')
    return reduced_form/first_stage


def randomization_test(y,a,max_allocations=50000):
    y=finite(y,maximum=24);a=binary(a);aligned(y,a);k=int(sum(a));n=len(y);count=math.comb(n,k)
    if not 0<k<n or count>max_allocations:raise ValueError('Complete-randomization enumeration exceeds supported design')
    observed=difference(y,a);extreme=0
    for chosen in itertools.combinations(range(n),k):
        treated=set(chosen);stat=difference(y,[int(i in treated) for i in range(n)])
        extreme+=abs(stat)>=abs(observed)-1e-12
    return {'observed':observed,'two_sided_exact_p':extreme/count,'allocations':count,'null':'sharp zero effect for every unit under complete randomization'}


def percentile(values,q):
    values=sorted(finite(values))
    if not 0<=q<=1:raise ValueError('Quantile in [0,1] required')
    pos=(len(values)-1)*q;i=int(pos);return values[i] if i==len(values)-1 else values[i]+(pos-i)*(values[i+1]-values[i])


def bootstrap_mean(x,repetitions=400,seed=17):
    x=finite(x,minimum=2,maximum=4000)
    if type(repetitions) is not int or not 50<=repetitions<=2000:raise ValueError('Bounded bootstrap count required')
    rng=random.Random(seed);draws=[statistics.fmean(rng.choices(x,k=len(x))) for _ in range(repetitions)]
    return [percentile(draws,.025),percentile(draws,.975)]


def e_value(rr):
    if not math.isfinite(rr) or rr<=0:raise ValueError('Positive finite risk ratio required')
    r=max(rr,1/rr);return r+math.sqrt(r)*math.sqrt(r-1)


def bias_factor(rr_ua,rr_uy):
    if not all(math.isfinite(v) and v>=1 for v in [rr_ua,rr_uy]):raise ValueError('Sensitivity strengths must be at least one')
    return rr_ua*rr_uy/(rr_ua+rr_uy-1)


def binary_ate_bounds(y,a):
    y=binary(y);a=binary(a);aligned(y,a);n=len(y);p1=sum(a)/n;p11=sum(v*t for v,t in zip(y,a))/n;p01=sum(v*(1-t) for v,t in zip(y,a))/n
    return [p11-p01-p1,p11-p01+1-p1]


def mediation_linear(alpha_a,beta_a,beta_m):
    finite([alpha_a,beta_a,beta_m]);indirect=alpha_a*beta_m
    return {'direct':beta_a,'indirect':indirect,'total':beta_a+indirect,'scope':'linear additive structural model, no interaction, independent exogenous errors'}


def longitudinal_risk(a0,a1):
    binary([a0,a1]);p_l=.2+.5*a0
    return sum((p_l if l else 1-p_l)*(.1+.15*l-.04*a0-.03*a1) for l in (0,1))


def transport_effect(effects,target_masses):
    effects=finite(effects);target_masses=finite(target_masses);aligned(effects,target_masses)
    if min(target_masses)<0 or abs(sum(target_masses)-1)>1e-10:raise ValueError('Target distribution required')
    return weighted_mean(effects,target_masses)


def policy_value_scores(y,a,p,mu0,mu1,policy,cost=0):
    y=finite(y);a=binary(a);p=probability(p);mu0=finite(mu0);mu1=finite(mu1);policy=binary(policy);aligned(y,a,p,mu0,mu1,policy)
    if not math.isfinite(cost):raise ValueError('Finite treatment cost required')
    return [d*(m1+t/e*(v-m1)-cost)+(1-d)*(m0+(1-t)/(1-e)*(v-m0)) for v,t,e,m0,m1,d in zip(y,a,p,mu0,mu1,policy)]


def crossfit_cells(rows,folds=4,seed=101):
    """Out-of-fold cell means and propensity; only (x,w,a,y,id) used.

    Stratifies folds by pre-treatment cells and treatment, never by outcomes.
    """
    rows=list(rows)
    if type(folds) is not int or not 2<=folds<=8 or len(rows)>10000:raise ValueError('Bounded cross-fitting required')
    groups={}
    for i,r in enumerate(rows):
        binary([r['x'],r['w'],r['a']]);finite([r['y']]);groups.setdefault((r['x'],r['w'],r['a']),[]).append(i)
    if len(groups)!=8 or min(map(len,groups.values()))<folds:raise ValueError('All eight cell-arm groups need fold support')
    rng=random.Random(seed);assignment=[-1]*len(rows)
    for key in sorted(groups):
        indices=groups[key][:];rng.shuffle(indices)
        for k,i in enumerate(indices):assignment[i]=k%folds
    pred=[None]*len(rows)
    for fold in range(folds):
        train=[r for i,r in enumerate(rows) if assignment[i]!=fold];cells={}
        for key in itertools.product((0,1),repeat=2):
            cell=[r for r in train if (r['x'],r['w'])==key];means=[statistics.fmean(r['y'] for r in cell if r['a']==a) for a in (0,1)]
            cells[key]=(statistics.fmean(r['a'] for r in cell),*means,statistics.fmean(r['y'] for r in cell))
        for i,r in enumerate(rows):
            if assignment[i]==fold:
                p,m0,m1,m=cells[(r['x'],r['w'])];pred[i]={'fold':fold,'p':p,'mu0':m0,'mu1':m1,'mean_y':m}
    return pred


def plr_slope(y,a,p,mean_y):
    y=finite(y);a=binary(a);p=probability(p);mean_y=finite(mean_y);aligned(y,a,p,mean_y)
    residual_a=[v-e for v,e in zip(a,p)];den=math.fsum(v*v for v in residual_a)
    if den<1e-12:raise ValueError('Residual treatment variation missing')
    return math.fsum(v*(u-m) for v,u,m in zip(residual_a,y,mean_y))/den
