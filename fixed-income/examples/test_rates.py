import math,unittest
from rates_core import *
from bondbench import CURVES,SHOCKS,STRATEGIES,LIABILITY,positions,scenario
class RatesTests(unittest.TestCase):
    def setUp(self):self.c=Curve([1,2,3,4,5],[.02,.024,.028,.031,.034])
    def test_nan_rejected(self):
        with self.assertRaises(ValueError):num(float('nan'))
    def test_bool_rejected(self):
        with self.assertRaises(ValueError):num(True)
    def test_integer_guard(self):
        with self.assertRaises(ValueError):integer(1.5)
    def test_actual_leap_day(self):self.assertEqual(year_fraction('2024-02-28','2024-03-01'),2/365)
    def test_actual_360(self):self.assertEqual(year_fraction('2026-01-01','2026-01-31',360),30/360)
    def test_daycount_reverse(self):
        with self.assertRaises(ValueError):year_fraction('2026-02-01','2026-01-01')
    def test_daycount_unsupported(self):
        with self.assertRaises(ValueError):year_fraction('2026-01-01','2026-02-01',366)
    def test_accrued_known(self):self.assertEqual(accrued(100,.04,2,45,180),.5)
    def test_accrued_boundary(self):self.assertEqual(accrued(100,.04,2,180,180),2)
    def test_accrued_invalid(self):
        with self.assertRaises(ValueError):accrued(100,.04,2,181,180)
    def test_cashflows_principal_once(self):self.assertEqual(sum(c for t,c in bond_flows(100,.04,5,2)),120)
    def test_cashflows_frequency(self):self.assertEqual(bond_flows(100,.04,1,2),[(.5,2.),(1.,102.)])
    def test_par_coupon_equals_yield(self):self.assertAlmostEqual(price_yield(100,.04,5,.04,2),100)
    def test_zero_yield(self):self.assertAlmostEqual(price_yield(100,.04,5,0),120)
    def test_zero_coupon(self):self.assertAlmostEqual(price_yield(100,0,5,.05),100/1.05**5)
    def test_negative_yield(self):self.assertGreater(price_yield(100,0,2,-.01),100)
    def test_yield_numeric_range(self):
        with self.assertRaises(ValueError):price_yield(100,.04,5,-1)
    def test_yield_solver_roundtrip(self):self.assertAlmostEqual(yield_to_maturity(price_yield(100,.04,5,.06,2),100,.04,5,2),.06)
    def test_yield_price_guard(self):
        with self.assertRaises(ValueError):yield_to_maturity(0,100,.04,5)
    def test_yield_solver_negative(self):self.assertAlmostEqual(yield_to_maturity(price_yield(100,0,3,-.02),100,0,3),-.02)
    def test_macaulay_zero_is_maturity(self):self.assertAlmostEqual(yield_risk(100,0,5,.05)['macaulay'],5)
    def test_modified_macaulay_relation(self):
        r=yield_risk(100,.04,5,.05,2);self.assertAlmostEqual(r['modified'],r['macaulay']/1.025)
    def test_yield_dv01_derivative(self):
        r=yield_risk(100,.04,5,.05);h=1e-6;d=(price_yield(100,.04,5,.05-h)-price_yield(100,.04,5,.05+h))/(2*h);self.assertAlmostEqual(r['dv01'],d*.0001,places=8)
    def test_yield_convexity_derivative(self):
        r=yield_risk(100,.04,5,.05);h=1e-4;p=r['price'];v=(price_yield(100,.04,5,.05-h)+price_yield(100,.04,5,.05+h)-2*p)/(h*h*p);self.assertAlmostEqual(r['convexity'],v,places=5)
    def test_curve_time_zero(self):self.assertEqual(self.c.df(0),1)
    def test_curve_nodes(self):self.assertAlmostEqual(self.c.df(2),math.exp(-.048))
    def test_curve_log_interpolation(self):self.assertAlmostEqual(self.c.df(1.5),math.sqrt(self.c.df(1)*self.c.df(2)))
    def test_curve_first_interval(self):self.assertAlmostEqual(self.c.df(.5),math.exp(-.01))
    def test_curve_no_extrapolation(self):
        with self.assertRaises(ValueError):self.c.df(6)
    def test_curve_duplicate_guard(self):
        with self.assertRaises(ValueError):Curve([1,1],[.02,.03])
    def test_curve_dimension_guard(self):
        with self.assertRaises(ValueError):Curve([1,2],[.02])
    def test_curve_negative_rates_valid(self):self.assertGreater(Curve([1],[-.01]).df(1),1)
    def test_curve_bump_parallel(self):self.assertAlmostEqual(self.c.bump(.01).df(3),self.c.df(3)*math.exp(-.03))
    def test_curve_bump_dimension(self):
        with self.assertRaises(ValueError):self.c.bump([.01])
    def test_pv_additive(self):self.assertAlmostEqual(pv([(1,10),(2,20)],self.c),pv([(1,10)],self.c)+pv([(2,20)],self.c))
    def test_continuous_duration_zero(self):self.assertAlmostEqual(curve_risk([(5,100)],self.c)['duration'],5)
    def test_continuous_convexity_zero(self):self.assertAlmostEqual(curve_risk([(5,100)],self.c)['convexity'],25)
    def test_curve_risk_positive_guard(self):
        with self.assertRaises(ValueError):curve_risk([(1,-1)],self.c)
    def test_key_sum_parallel(self):
        flows=bond_flows(100,.04,5);self.assertAlmostEqual(sum(key_dv01(flows,self.c)),curve_risk(flows,self.c)['dv01'],places=10)
    def test_key_zero_local(self):
        v=key_dv01([(3,100)],self.c);self.assertEqual(v[0],0);self.assertEqual(v[4],0);self.assertGreater(v[2],0)
    def test_par_curve_reprice(self):
        for n in range(1,6):self.assertAlmostEqual(pv(bond_flows(100,par_coupon(self.c,n),n),self.c),100)
    def test_bootstrap_recovers_discount(self):
        b=bootstrap_par([par_coupon(self.c,n) for n in range(1,6)])
        for t in self.c.times:self.assertAlmostEqual(b.df(t),self.c.df(t))
    def test_bootstrap_negative_rate(self):self.assertGreater(bootstrap_par([-.01]).df(1),1)
    def test_bootstrap_invalid_final_cash(self):
        with self.assertRaises(ValueError):bootstrap_par([-1])
    def test_forward_no_arbitrage_identity(self):
        f=forward(self.c,1,3)['simple'];self.assertAlmostEqual(self.c.df(1),self.c.df(3)*(1+f*2))
    def test_forward_invalid_dates(self):
        with self.assertRaises(ValueError):forward(self.c,2,1)
    def test_zspread_roundtrip(self):
        flows=bond_flows(100,.04,5);p=sum(v*self.c.df(t)*math.exp(-.012*t) for t,v in flows);self.assertAlmostEqual(zspread(p,flows,self.c),.012)
    def test_zspread_negative_cash_guard(self):
        with self.assertRaises(ValueError):zspread(100,[(1,-10)],self.c)
    def test_credit_no_default(self):self.assertAlmostEqual(credit_zero(100,self.c,5,0,.4)['price'],100*self.c.df(5))
    def test_credit_full_maturity_recovery(self):self.assertAlmostEqual(credit_zero(100,self.c,5,.2,1)['price'],100*self.c.df(5))
    def test_credit_expected_loss(self):self.assertAlmostEqual(expected_loss(100,.02,.6),1.2)
    def test_credit_probability_guard(self):
        with self.assertRaises(ValueError):expected_loss(100,1.1,.6)
    def test_repo_capital_conservation(self):
        r=repo(100,.05,.04,30);self.assertEqual(r['loan']+r['initial_equity'],100);self.assertAlmostEqual(r['repayment'],r['loan']+r['interest'])
    def test_repo_full_haircut(self):self.assertEqual(repo(100,1,.04,30)['loan'],0)
    def test_overnight_day_weights(self):self.assertAlmostEqual(overnight([.03,.04],[1,3])['factor'],(1+.03/360)*(1+.04*3/360))
    def test_overnight_invalid_factor(self):
        with self.assertRaises(ValueError):overnight([-400],[1])
    def test_tips_original_principal_floor(self):self.assertEqual(tips_principal(100,.9),90);self.assertEqual(tips_redemption(100,.9),100)
    def test_swap_par_zero(self):self.assertAlmostEqual(swap(self.c,5,par_coupon(self.c,5))['receive_fixed'],0)
    def test_swap_fixed_increase(self):self.assertGreater(swap(self.c,5,.04)['receive_fixed'],swap(self.c,5,.03)['receive_fixed'])
    def test_multicurve_projection_not_discount_identity(self):
        s=multicurve_swap([.98,.95],[.04,.05],[1,1],.04);self.assertAlmostEqual(s['receive_fixed'],100*(.04*(.98+.95)-(.04*.98+.05*.95)))
    def test_fra_settlement_sign(self):self.assertGreater(fra_settlement(100,.05,.04,.5),0)
    def test_hedge_zero_denominator(self):self.assertIsNone(hedge_units(1,0))
    def test_hedge_signed_position(self):self.assertEqual(hedge_units(1,.25),-4)
    def test_case_initial_pv_and_duration(self):
        for name,rates in CURVES.items():
            c=Curve([1,2,3,4,5],rates)
            for strategy in STRATEGIES:self.assertAlmostEqual(pv(positions(c,strategy),c),pv(LIABILITY,c))
            self.assertAlmostEqual(curve_risk(positions(c,'duration_match'),c)['dollar_duration'],curve_risk(LIABILITY,c)['dollar_duration'])
    def test_case_cashflow_matching_all_shocks(self):
        for name in CURVES:
            for shock in SHOCKS:self.assertAlmostEqual(scenario(name,'cashflow_match',shock)['surplus'],0)
    def test_case_duration_matching_twist_residual(self):
        r=scenario('upward','duration_match','twist');self.assertGreater(abs(r['surplus']),.01);self.assertIsNone(r['parallel_second_surplus'])
if __name__=='__main__':unittest.main()
