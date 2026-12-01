"""Known identities, graph counterexamples, design limits and observable-only fits."""
import itertools,math,statistics,unittest
from causal_core import *
from causalbench import cohort,frontdoor_law,iv_law,panel,panel_did,staggered,rd_data,population_law


class CausalTests(unittest.TestCase):
    def setUp(self):self.y=[1,3,2,4];self.a=[0,1,0,1];self.p=[.5]*4;self.m0=[1,1,2,2];self.m1=[3,3,4,4]
    def near(self,x,y,tol=1e-10):
        if isinstance(y,(list,tuple)):
            self.assertEqual(len(x),len(y))
            for a,b in zip(x,y):self.near(a,b,tol)
        else:self.assertLessEqual(abs(x-y),tol*max(1,abs(y)))
    def test_weighted_mean(self):self.near(weighted_mean([1,3],[1,3]),2.5)
    def test_mean_negative_weights_reject(self):
        with self.assertRaises(ValueError):weighted_mean([1,2],[-1,2])
    def test_empty_reject(self):
        with self.assertRaises(ValueError):weighted_mean([])
    def test_nan_reject(self):
        with self.assertRaises(ValueError):finite([math.nan])
    def test_ess_scale_invariance(self):self.near(effective_sample_size([1,2,3]),18/7);self.near(effective_sample_size([1e308,1e308]),2)
    def test_ess_degenerate(self):self.near(effective_sample_size([0,0,5]),1)
    def test_ess_zero_reject(self):
        with self.assertRaises(ValueError):effective_sample_size([0,0])
    def test_difference(self):self.near(difference(self.y,self.a),2)
    def test_difference_missing_arm(self):
        with self.assertRaises(ValueError):difference(self.y,[1]*4)
    def test_difference_se(self):self.near(difference_se(self.y,self.a),math.sqrt(.5))
    def test_interval(self):self.near(normal_interval(2,1,z=2),[0,4])
    def test_interval_invalid(self):
        with self.assertRaises(ValueError):normal_interval(0,-1)
    def test_gformula(self):self.near(gformula(self.m0,self.m1),2)
    def test_gformula_weighted(self):self.near(gformula([0,0],[1,3],[.8,.2]),1.4)
    def test_ipw_hajek(self):self.near(ipw(self.y,self.a,self.p),2)
    def test_ipw_ht(self):self.near(ipw(self.y,self.a,self.p,kind='ht'),2)
    def test_ipw_att(self):self.near(ipw(self.y,self.a,self.p,target='att'),2)
    def test_overlap(self):self.near(ipw(self.y,self.a,self.p,target='overlap'),2)
    def test_ipw_no_silent_clip(self):
        for bad in [0,1,-.1,1.1]:
            with self.assertRaises(ValueError):ipw(self.y,self.a,[bad]*4)
    def test_ipw_invalid_target(self):
        with self.assertRaises(ValueError):ipw(self.y,self.a,self.p,target='att',kind='ht')
    def test_aipw_known_outcomes(self):self.near(aipw_scores(self.y,self.a,self.p,self.m0,self.m1),[2]*4)
    def test_aipw_normal_summary(self):self.near(score_summary([2]*8)['normal_95_interval'],[2,2])
    def test_dr_correct_propensity(self):self.near(dr_expectation([.5,.5],[.2,.8],[1,3],[3,7],[.2,.8],[0,0],[0,0]),3)
    def test_dr_correct_outcomes(self):self.near(dr_expectation([.5,.5],[.2,.8],[1,3],[3,7],[.5,.5],[1,3],[3,7]),3)
    def test_dr_both_wrong(self):self.near(dr_expectation([.5,.5],[.2,.8],[1,3],[3,7],[.5,.5],[0,0],[0,0]),4.8)
    def test_smd_fixed_reference(self):
        x=[0,1,2,3];a=[0,0,1,1];self.near(standardized_difference(x,a),2/math.sqrt(.5));self.near(standardized_difference(x,a,[1,2,2,1]),(7/3-2/3)/math.sqrt(.5))
    def test_smd_identical_constants(self):self.near(standardized_difference([1]*4,self.a),0)
    def test_smd_zero_variance_different_means(self):self.assertIsNone(standardized_difference([0,1,0,1],self.a))
    def test_matching_exact_ties(self):self.near(nearest_match_att(self.y,self.a,[.2,.2,.8,.8],caliper=0)['estimate'],2)
    def test_matching_reuse(self):
        result=nearest_match_att([1,3,4],[0,1,1],[.5]*3);self.near(result['control_weights'],[2]);self.near(result['estimate'],2.5)
    def test_matching_partial_target(self):
        r=nearest_match_att([1,3,4],[0,1,1],[.2,.2,.8],caliper=.1);self.near(r['matched_fraction'],.5)
    def test_matching_no_match(self):
        with self.assertRaises(ValueError):nearest_match_att([1,3],[0,1],[.2,.8],caliper=.1)
    def test_graph_cycle_reject(self):
        with self.assertRaises(ValueError):graph(['A','B'],[('A','B'),('B','A')])
    def test_graph_unknown_reject(self):
        with self.assertRaises(ValueError):graph(['A'],[('A','B')])
    def test_chain_open(self):self.assertFalse(d_separated(['A','M','Y'],[('A','M'),('M','Y')],['A'],['Y']))
    def test_chain_conditioned_closed(self):self.assertTrue(d_separated(['A','M','Y'],[('A','M'),('M','Y')],['A'],['Y'],['M']))
    def test_fork_conditioned_closed(self):self.assertTrue(d_separated(['A','X','Y'],[('X','A'),('X','Y')],['A'],['Y'],['X']))
    def test_collider_unconditioned_closed(self):self.assertTrue(d_separated(['A','C','Y'],[('A','C'),('Y','C')],['A'],['Y']))
    def test_collider_conditioning_opens(self):self.assertFalse(d_separated(['A','C','Y'],[('A','C'),('Y','C')],['A'],['Y'],['C']))
    def test_collider_descendant_opens(self):self.assertFalse(d_separated(['A','C','Y','D'],[('A','C'),('Y','C'),('C','D')],['A'],['Y'],['D']))
    def test_graph_iterable_contract(self):self.assertTrue(d_separated(iter(['A','C','Y']),iter([('A','C'),('Y','C')]),['A'],['Y']))
    def test_backdoor_confounder(self):self.assertTrue(backdoor_valid(['A','X','Y'],[('X','A'),('X','Y'),('A','Y')],'A','Y',['X']))
    def test_backdoor_empty_fails(self):self.assertFalse(backdoor_valid(['A','X','Y'],[('X','A'),('X','Y'),('A','Y')],'A','Y'))
    def test_backdoor_descendant_reject(self):self.assertFalse(backdoor_valid(['A','M','Y'],[('A','M'),('M','Y')],'A','Y',['M']))
    def test_backdoor_unconfounded_empty(self):self.assertTrue(backdoor_valid(['A','Y'],[('A','Y')],'A','Y'))
    def test_frontdoor_true_effect(self):self.near(frontdoor_binary(frontdoor_law())['difference'],.3)
    def test_frontdoor_missing_support(self):
        j={v:0.0 for v in itertools.product((0,1),repeat=3)};j[(0,0,0)]=1
        with self.assertRaises(ValueError):frontdoor_binary(j)
    def test_qr_exact_linear(self):self.near(least_squares([[1,k] for k in range(5)],[2+3*k for k in range(5)])['coefficients'],[2,3])
    def test_qr_weighted_exact(self):self.near(least_squares([[1,k] for k in range(5)],[2+3*k for k in range(5)],[1,2,3,4,5])['coefficients'],[2,3])
    def test_qr_residual_orthogonal(self):
        f=least_squares([[1,k] for k in range(5)],[1,1,4,2,5]);self.near(sum(f['residuals']),0);self.near(sum(k*v for k,v in enumerate(f['residuals'])),0)
    def test_hc1_intercept_sample_mean(self):
        y=[1,2,4,8];f=least_squares([[1]]*4,y);self.near(f['hc1_covariance'][0][0],statistics.variance(y)/4)
    def test_hc1_zero_weights_excluded(self):
        f=least_squares([[1]]*4,[1,3,99,99],[1,1,0,0]);self.near(f['coefficients'],[2]);self.near(f['hc1_covariance'][0][0],1)
    def test_rank_deficient_reject(self):
        with self.assertRaises(ValueError):least_squares([[1,1]]*4,[1,2,3,4])
    def test_2sls_known_point(self):
        z=[[1,k] for k in range(8)];x=[[1,2*k] for k in range(8)];r=two_stage_least_squares(z,x,[1+6*k for k in range(8)]);self.near(r['coefficients'],[1,3]);self.assertNotIn('hc1_covariance',r)
    def test_2sls_underidentified_reject(self):
        with self.assertRaises(ValueError):two_stage_least_squares([[1]]*4,[[1,i] for i in range(4)],[1,2,3,4])
    def test_did_parallel(self):self.near(panel_did(panel()),2)
    def test_did_nonparallel_bias(self):self.near(panel_did(panel(.3)),3.2)
    def test_staggered_negative_weight(self):
        r,b=staggered();self.assertLess(min(v['twfe_treated_weight'] for v in r),0);self.near(sum(v['twfe_treated_weight'] for v in r),1);self.near(b,sum(v['twfe_treated_weight']*v['oracle_effect'] for v in r))
    def test_group_time_never_control(self):
        for r in staggered()[0]:
            if r['treated']:self.near(r['group_time_att'],r['oracle_effect'])
    def test_rd_linear_known_jump(self):
        x=[-.9,-.6,-.2,.2,.6,.9];y=[1+2*v+3*(v>=0) for v in x];self.near(local_linear_jump(x,y,bandwidth=1)['jump'],3)
    def test_rd_curvature_bias_shrinks(self):
        r=rd_data();x=[v['running'] for v in r];y=[v['outcome'] for v in r];self.assertLess(abs(local_linear_jump(x,y,bandwidth=.2)['jump']-1.5),abs(local_linear_jump(x,y,bandwidth=.8)['jump']-1.5))
    def test_rd_missing_side_reject(self):
        with self.assertRaises(ValueError):local_linear_jump([1,2,3],[1,2,3],bandwidth=4)
    def test_wald_late(self):self.near(iv_law()['wald'],2);self.near(iv_law()['oracle_population_ate'],2.05)
    def test_wald_exclusion_violation(self):self.near(iv_law(.55,.2)['wald'],2+.2/.55)
    def test_wald_zero_reject(self):
        with self.assertRaises(ValueError):wald(1,0)
    def test_randomization_exact(self):
        r=randomization_test([0,0,0,1,1,1],[0,0,0,1,1,1]);self.near(r['two_sided_exact_p'],.1);self.assertEqual(r['allocations'],20)
    def test_randomization_cap_reject(self):
        with self.assertRaises(ValueError):randomization_test(list(range(24)),[0]*12+[1]*12)
    def test_percentile(self):self.near(percentile([0,10],.25),2.5)
    def test_bootstrap_constant(self):self.near(bootstrap_mean([2]*8,repetitions=50),[2,2])
    def test_evalue_null_inverse(self):self.near(e_value(1),1);self.near(e_value(.5),e_value(2));self.near(e_value(2),2+math.sqrt(2))
    def test_bias_factor(self):self.near(bias_factor(3,3),1.8)
    def test_binary_bounds(self):self.near(binary_ate_bounds([1,0,1,0],[1,1,0,0]),[-.5,.5])
    def test_mediation_identity(self):r=mediation_linear(2,1,3);self.near([r['direct'],r['indirect'],r['total']],[1,6,7])
    def test_longitudinal_risks(self):self.near([longitudinal_risk(0,0),longitudinal_risk(1,1)],[.13,.135])
    def test_transport_different_targets(self):self.near(transport_effect([1,3],[.8,.2]),1.4);self.near(transport_effect([1,3],[.4,.6]),2.2)
    def test_policy_known_outcomes(self):self.near(policy_value_scores(self.y,self.a,self.p,self.m0,self.m1,[1]*4,cost=.5),[2.5,2.5,3.5,3.5])
    def test_crossfit_heldout_outcome_not_read(self):
        r=cohort(n=400);p=crossfit_cells(r);altered=[dict(v) for v in r];altered[0]['y']+=10000;q=crossfit_cells(altered);self.assertEqual(p[0],q[0])
    def test_crossfit_oracle_columns_ignored(self):
        r=cohort(n=400);clean=[{k:v[k] for k in ['id','x','w','a','y']} for v in r];self.assertEqual(crossfit_cells(r),crossfit_cells(clean))
    def test_crossfit_support_reject(self):
        with self.assertRaises(ValueError):crossfit_cells([{'id':i,'x':0,'w':0,'a':i%2,'y':i} for i in range(20)])
    def test_plr_heterogeneous_weighted_target(self):
        law=population_law();ato=weighted_mean([r['tau'] for r in law],[r['mass']*r['e']*(1-r['e']) for r in law]);self.assertNotAlmostEqual(ato,1.75,places=3)


if __name__=='__main__':unittest.main()
