import math,unittest
from investment_core import *
from portfoliobench import paths,simulate
class InvestmentTests(unittest.TestCase):
    def test_nonfinite(self):
        with self.assertRaises(ValueError):number(float('nan'))
    def test_boolean_not_money(self):
        with self.assertRaises(ValueError):number(True)
    def test_future_compound(self):self.assertAlmostEqual(future(100,.1,2),121)
    def test_present_inverse(self):self.assertAlmostEqual(present(future(100,.03,5),.03,5),100)
    def test_total_loss(self):self.assertEqual(future(100,-1,2),0)
    def test_invalid_discount(self):
        with self.assertRaises(ValueError):present(100,-1,2)
    def test_real_not_subtraction(self):self.assertAlmostEqual(real_rate(.06,.03),1.06/1.03-1)
    def test_invalid_inflation(self):
        with self.assertRaises(ValueError):real_rate(.1,-1)
    def test_distribution_in_total_return(self):self.assertAlmostEqual(total_return(100,95,10,1),.04)
    def test_zero_initial_undefined(self):
        with self.assertRaises(ValueError):total_return(0,100)
    def test_geometric_volatility_drag(self):self.assertLess(geometric([.1,-.1]),0)
    def test_geometric_zero_wealth(self):self.assertEqual(geometric([.1,-1]),-1)
    def test_empty_returns(self):
        with self.assertRaises(ValueError):geometric([])
    def test_return_below_loss(self):
        with self.assertRaises(ValueError):geometric([-1.1])
    def test_sample_ddof(self):self.assertAlmostEqual(sample_risk([0,.1])['variance'],.005)
    def test_covariance_pairing(self):self.assertAlmostEqual(covariance([0,.1],[0,.2]),.01)
    def test_covariance_lengths(self):
        with self.assertRaises(ValueError):covariance([0,.1],[0])
    def test_weights_sum(self):
        with self.assertRaises(ValueError):portfolio([.5,.3],[.1,.2],[[1,0],[0,1]])
    def test_covariance_indefinite(self):
        with self.assertRaises(ValueError):portfolio([.5,.5],[.1,.2],[[1,2],[2,1]])
    def test_covariance_singular_valid(self):self.assertAlmostEqual(two_asset(.5,.2,.2,1)['volatility'],.2)
    def test_perfect_negative_correlation(self):self.assertAlmostEqual(two_asset(.5,.2,.2,-1)['volatility'],0)
    def test_minimum_weight(self):self.assertAlmostEqual(min_variance(.2,.1,0)['weight'],.2)
    def test_minimum_degenerate(self):self.assertTrue(min_variance(.2,.2,1)['degenerate'])
    def test_drawdown_recovery(self):
        z=drawdowns([.1,-.2,.25]);self.assertAlmostEqual(z['maximum_drawdown'],-.2);self.assertAlmostEqual(z['rows'][-1]['drawdown'],0)
    def test_tail_order_statistic(self):self.assertEqual(historical_tail([.1,-.1,.05,-.02],.75)['var_loss'],.02)
    def test_tail_conditional_mass(self):self.assertEqual(historical_tail([.1,-.1,.05,-.02],.75)['es_loss'],.1)
    def test_tail_fractional_boundary(self):self.assertAlmostEqual(historical_tail([-.1,-.04,0,.1],.625)['es_loss'],(.1+.5*.04)/1.5)
    def test_bond_par(self):self.assertAlmostEqual(bond(1000,.04,.04,5)['price'],1000)
    def test_bond_monotone(self):self.assertGreater(bond(1000,.04,.03,5)['price'],bond(1000,.04,.05,5)['price'])
    def test_zero_coupon_duration(self):self.assertAlmostEqual(bond(1000,0,.05,5)['macaulay'],5)
    def test_duration_numerical_derivative(self):
        z=bond(1000,.04,.05,5);dy=1e-5;derivative=(bond(1000,.04,.05+dy,5)['price']-bond(1000,.04,.05-dy,5)['price'])/(2*dy);self.assertAlmostEqual(-derivative/z['price'],z['modified'],places=7)
    def test_gordon_convergence(self):self.assertAlmostEqual(gordon(3,.08,.02),50)
    def test_gordon_invalid(self):
        with self.assertRaises(ValueError):gordon(3,.02,.03)
    def test_capm_not_promised(self):self.assertAlmostEqual(capm(.02,1.2,.07),.08)
    def test_beta_zero_market_variance(self):self.assertIsNone(beta([0,.1],[0,0]))
    def test_fx_cross_term(self):self.assertAlmostEqual(fx(.1,-.05),.045)
    def test_fee_drag(self):self.assertLess(fee_path(100,.05,.01,20),fee_path(100,.05,0,20))
    def test_constant_sharpe_undefined(self):self.assertIsNone(sharpe([.01,.01]))
    def test_active_risk_zero(self):self.assertIsNone(active_risk([.01,.02],[.01,.02])['information_ratio'])
    def test_irr_unique(self):self.assertAlmostEqual(irr([-100,0,121]),.1)
    def test_irr_multiple_signs_rejected(self):self.assertIsNone(irr([-100,230,-132]))
    def test_rebalance_self_financing(self):
        x=rebalance([700,300],[.6,.4],.01);self.assertAlmostEqual(sum(x['holdings'])+x['fee'],1000);self.assertAlmostEqual(x['holdings'][0]/x['wealth'],.6)
    def test_rebalance_trade_signs(self):
        x=rebalance([700,300],[.6,.4],.01);self.assertLess(x['trades'][0],0);self.assertGreater(x['trades'][1],0)
    def test_no_trade_no_cost(self):self.assertAlmostEqual(rebalance([600,400],[.6,.4],.01)['fee'],0)
    def test_flow_deposit_cost(self):
        x=apply_flow([600,400],100,.01);self.assertAlmostEqual(sum(x['holdings']),1099)
    def test_withdrawal_no_automatic_credit(self):
        x=apply_flow([60,40],200*-1,.01);self.assertGreater(x['unmet'],100);self.assertAlmostEqual(sum(x['holdings']),0);self.assertAlmostEqual(x['actual_flow']-x['fee'],-100)
    def test_bench_same_multiset_order(self):
        p=paths();self.assertEqual(sorted(p['early_crash']),sorted(p['late_crash']))
    def test_bench_capital_conservation(self):
        for r in simulate(paths()['baseline'])['ledger']:self.assertAlmostEqual(r['closing'],r['opening']+r['actual_flow']-r['flow_fee']-r['rebalance_fee']+r['market_pnl']-r['ongoing_fee'],places=6)
    def test_bench_decision_before_return(self):
        a=paths()['baseline'];b=a.copy();b[0]=(-.5,0,0);self.assertEqual(simulate(a,'threshold')['ledger'][0]['rebalance'],simulate(b,'threshold')['ledger'][0]['rebalance'])
    def test_bench_all_rules_complete(self):
        for rule in ['hold','calendar','threshold']:
            x=simulate(paths()['early_crash'],rule);self.assertEqual(len(x['ledger']),24);self.assertEqual(len(x['positions']),72);self.assertEqual(x['summary']['unmet'],0)
    def test_bench_no_borrowing_under_depletion(self):
        x=simulate([(0,0,0)]*24,initial=10,contribution=0,withdrawal=100);self.assertGreater(x['summary']['unmet'],0);self.assertTrue(all(p['value']>=0 for p in x['positions']))
    def test_annualization_constant(self):self.assertAlmostEqual(annualized([.01]*12),1.01**12-1)
if __name__=='__main__':unittest.main()
