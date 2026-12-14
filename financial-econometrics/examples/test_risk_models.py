"""Check analytic examples, boundary cases and chronological evaluation."""

import math
import unittest

import risk_models as model
from riskbench import MODELS, TRAIN, forecast, run, synthetic_returns


class ModelTests(unittest.TestCase):
    def test_beta_and_alpha_with_intercept(self):
        alpha,beta,residual = model.factor_ols([-.019,.001,.021],[-.01,0,.01])
        self.assertAlmostEqual(alpha,.001)
        self.assertAlmostEqual(beta,2)
        self.assertTrue(all(abs(x)<1e-14 for x in residual))

    def test_undefined_beta(self):
        with self.assertRaises(ValueError):
            model.factor_ols([1,2,3],[2,2,2])

    def test_ewma_hand_calculation(self):
        self.assertAlmostEqual(model.ewma_update(.0001,-.04),.00019)

    def test_garch_hand_calculation(self):
        self.assertAlmostEqual(model.garch_update(.0001,-.04,.000005,.08,.87),.00022)

    def test_nonstationary_garch_rejected(self):
        with self.assertRaises(ValueError):
            model.garch_update(.0001,-.04,.000005,.1,.9)

    def test_fractional_es(self):
        var,es=model.empirical_tail([-2,0,1,3,10],.7)
        self.assertEqual(var,3)
        self.assertAlmostEqual(es,11.5/1.5)

    def test_exact_boundary_es(self):
        self.assertEqual(model.empirical_tail([-2,0,1,3],.75),(1,3))

    def test_degenerate_tail_retains_negative_loss(self):
        var,es=model.empirical_tail([-3,-3,-3],.99)
        self.assertEqual(var,-3)
        self.assertAlmostEqual(es,-3)

    def test_tail_rejects_empty_nonfinite_and_invalid_confidence(self):
        for values,c in [([], .9),([1,float('nan')],.9),([1],1)]:
            with self.subTest(values=values,c=c),self.assertRaises(ValueError):
                model.empirical_tail(values,c)

    def test_normal_tail_known_quantities(self):
        var,es=model.normal_tail(0,.01,.975)
        self.assertAlmostEqual(var,.0195996398454)
        self.assertAlmostEqual(es,.0233780279220)

    def test_normal_degenerate_scale(self):
        self.assertEqual(model.normal_tail(.02,0,.975),(.02,.02))

    def test_strict_hits_and_transitions(self):
        actual=model.hit_diagnostics([0,1,2,3,1],[1]*5,.8)
        self.assertEqual(actual['hits'],2)
        self.assertEqual(actual['transitions'],[1,1,1,1])
        self.assertAlmostEqual(actual['lr_ind'],0)

    def test_no_hits_independence_undefined(self):
        d=model.hit_diagnostics([0]*10,[1]*10,.95)
        self.assertIsNone(d['lr_ind'])
        self.assertAlmostEqual(d['lr_uc'],-20*math.log(.95))

    def test_equal_count_cluster_has_higher_independence_statistic(self):
        cluster=model.hit_diagnostics([0,0,0,1,1,1,1,0,0],[.5]*9,.75)
        baseline=model.hit_diagnostics([0,0,1,1,0,0,1,1,0],[.5]*9,.75)
        self.assertEqual(cluster['hits'],baseline['hits'])
        self.assertEqual(cluster['lr_uc'],baseline['lr_uc'])
        self.assertEqual(baseline['lr_ind'],0)
        self.assertGreater(cluster['lr_ind'],baseline['lr_ind'])

    def test_pinball_direction(self):
        self.assertAlmostEqual(model.pinball(4,3,.975),.975)
        self.assertAlmostEqual(model.pinball(2,3,.975),.025)

    def test_covariance_extremes(self):
        self.assertAlmostEqual(model.portfolio_volatility(.5,.02,.02,-1),0)
        self.assertAlmostEqual(model.portfolio_volatility(.5,.02,.02,1),.02)

    def test_expected_loss(self):
        self.assertAlmostEqual(model.expected_loss(.02,.4,1000),8)
        with self.assertRaises(ValueError):
            model.expected_loss(2,.4,1000)

    def test_stress_cash_amounts(self):
        result=model.stress(-.30,.025,-.12,.015)
        self.assertAlmostEqual(result['equity'],16.5)
        self.assertAlmostEqual(result['bonds'],3.28125)
        self.assertAlmostEqual(result['loss'],22.48125)


class ExperimentTests(unittest.TestCase):
    def test_archive_shape_and_uniform_cutoff(self):
        rows,forecasts,scenarios,summary=run()
        self.assertEqual((len(rows),len(forecasts),len(scenarios)),(700,1800,3))
        self.assertEqual(summary['test'],450)
        for step in range(TRAIN,700):
            day=forecasts[(step-TRAIN)*4:(step-TRAIN+1)*4]
            self.assertEqual(tuple(r['model'] for r in day),MODELS)
            for r in day:
                self.assertEqual((r['step'],r['last_observed']),(step,step-1))
                self.assertAlmostEqual(r['loss'],-rows[step]['portfolio'])
                self.assertGreaterEqual(r['es']+1e-12,r['var'])

    def test_no_target_or_future_leakage(self):
        rows=list(synthetic_returns())
        trained,params=forecast(rows)
        for step in (TRAIN,350,550):
            modified=[dict(row) for row in rows]
            modified[step]['portfolio']-=.2
            after,new_params=forecast(modified)
            self.assertEqual(params,new_params)
            index=(step-TRAIN)*4
            self.assertEqual(trained[:index],after[:index])
            for old,new in zip(trained[index:index+4],after[index:index+4]):
                self.assertEqual((old['var'],old['es']),(new['var'],new['es']))
                self.assertNotEqual(old['loss'],new['loss'])
            self.assertNotEqual(trained[index+5]['var'],after[index+5]['var'])

    def test_deterministic_observations(self):
        self.assertEqual(list(synthetic_returns()),list(synthetic_returns()))


if __name__=='__main__':
    unittest.main()
