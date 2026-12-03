import unittest
from corporate_core import *
from valuationbench import COMPANIES,SCENARIOS,forecast
class CorporateTests(unittest.TestCase):
    def test_nan_rejected(self):
        with self.assertRaises(ValueError):num(float('nan'))
    def test_bool_rejected(self):
        with self.assertRaises(ValueError):num(True)
    def test_discount_invalid(self):
        with self.assertRaises(ValueError):npv([1,2],-1)
    def test_npv_time_zero_not_discounted(self):self.assertEqual(npv([-100],.1),-100)
    def test_npv_zero_rate(self):self.assertEqual(npv([-100,60,60],0),20)
    def test_npv_known(self):self.assertAlmostEqual(npv([-100,60,60],.1),4.132231404958674)
    def test_npv_additivity(self):self.assertAlmostEqual(npv([-100,60,60],.1)+npv([-50,30,30],.1),npv([-150,90,90],.1))
    def test_irr_root(self):self.assertAlmostEqual(npv([-100,60,60],irr([-100,60,60])),0)
    def test_irr_multiple_rejected(self):self.assertIsNone(irr([-100,230,-132]))
    def test_irr_no_inflow(self):self.assertIsNone(irr([-100,-10]))
    def test_irr_negative_unique(self):self.assertAlmostEqual(irr([-100,90]),-.1)
    def test_mirr_future_reinvestment(self):self.assertAlmostEqual(mirr([-100,60,60],.08,.05),(123/100)**.5-1)
    def test_mirr_no_negative(self):self.assertIsNone(mirr([100,10],.1,.1))
    def test_annuity_zero_rate(self):self.assertEqual(equivalent_annuity(100,0,5),20)
    def test_annuity_reconciles(self):self.assertAlmostEqual(equivalent_annuity(30,.1,3)*annuity_factor(.1,3),30)
    def test_annuity_period_guard(self):
        with self.assertRaises(ValueError):annuity_factor(.1,0)
    def test_pi_initial_guard(self):
        with self.assertRaises(ValueError):profitability_index(0,[10],.1)
    def test_fcff_known(self):self.assertEqual(fcff(100,20,40,10,.2),50)
    def test_no_automatic_loss_tax_credit(self):self.assertEqual(fcff(-100,20,40,10,.2),-130)
    def test_fcfe_known(self):self.assertEqual(fcfe(60,20,40,10,5),35)
    def test_break_even_known(self):self.assertEqual(break_even(100,10,6),25)
    def test_break_even_no_margin(self):self.assertIsNone(break_even(100,5,6))
    def test_operating_leverage_known(self):self.assertEqual(operating_leverage(1000,600,300),4)
    def test_operating_loss_ratio(self):self.assertIsNone(operating_leverage(100,80,30))
    def test_capm_known(self):self.assertAlmostEqual(capm(.02,1.2,.05),.08)
    def test_beta_unrelever_inverse(self):self.assertAlmostEqual(relever_beta(unlever_beta(1.2,.5,.2),.5,.2),1.2)
    def test_wacc_market_mix(self):self.assertAlmostEqual(wacc(.1,.05,.4,.2),.076)
    def test_wacc_invalid_weight(self):
        with self.assertRaises(ValueError):wacc(.1,.05,1.1,.2)
    def test_tax_shield_perpetuity(self):self.assertEqual(tax_shield_perpetuity(200,.2),40)
    def test_issue_shares_and_cost(self):
        r=issue_shares(100,200,10,.03);self.assertEqual(r['issued'],20);self.assertEqual(r['net_cash'],194)
    def test_issue_invalid_price(self):
        with self.assertRaises(ValueError):issue_shares(100,200,0,.03)
    def test_ep_negative_spread(self):self.assertEqual(economic_profit(5,100,.1),-5)
    def test_perpetuity_convergence(self):
        with self.assertRaises(ValueError):perpetuity(100,.03,.03)
    def test_terminal_reinvestment(self):
        r=terminal(1000,.15,.2,.03,.15,.09);self.assertAlmostEqual(r['next_nopat'],123.6);self.assertAlmostEqual(r['next_fcff'],98.88)
    def test_terminal_infeasible_roic(self):
        with self.assertRaises(ValueError):terminal(1000,.15,.2,.03,.02,.09)
    def test_terminal_discount_guard(self):
        with self.assertRaises(ValueError):terminal(1000,.15,.2,.09,.15,.09)
    def test_dcf_terminal_not_year_zero(self):self.assertAlmostEqual(dcf([0],.1,110)['enterprise'],100)
    def test_midyear_only_explicit_flows(self):
        a=dcf([10],.1,100);b=dcf([10],.1,100,True);self.assertEqual(a['pv_terminal'],b['pv_terminal']);self.assertGreater(b['enterprise'],a['enterprise'])
    def test_bridge_claims(self):self.assertEqual(equity_bridge(1000,100,200,100,30,20,10)['per_share'],8.6)
    def test_negative_equity_not_negative_quote(self):
        r=equity_bridge(100,10,200,100);self.assertEqual(r['equity_raw'],-90);self.assertIsNone(r['per_share']);self.assertEqual(r['claim_gap'],90)
    def test_bridge_shares_guard(self):
        with self.assertRaises(ValueError):equity_bridge(100,10,20,0)
    def test_multiple_value(self):self.assertEqual(multiple_value(100,10),1000)
    def test_synergy_net_integration(self):self.assertEqual(synergy_value(1500,900,400,50),150)
    def test_probabilities_sum(self):
        with self.assertRaises(ValueError):scenario_value([.3,.3],[100,200])
    def test_expected_value(self):self.assertEqual(scenario_value([.25,.75],[100,200]),175)
    def test_reverse_margin_roundtrip(self):
        m=reverse_margin(2000,1000,.2,.025,.15,.09);self.assertAlmostEqual(terminal(1000,m,.2,.025,.15,.09)['terminal_value'],2000)
    def test_case_statement_and_cash_balance(self):
        for c in COMPANIES:
            for s in SCENARIOS:
                for r in forecast(c,s)['rows']:
                    self.assertAlmostEqual(r['assets'],r['liabilities']+r['equity']);self.assertAlmostEqual(r['cash'],r['opening_cash']+r['cfo']+r['cfi']+r['cff'])
    def test_case_economic_profit_equivalence(self):
        for c in COMPANIES:
            for s in SCENARIOS:
                r=forecast(c,s)['summary'];self.assertAlmostEqual(r['enterprise'],r['economic_profit_value'])
    def test_case_fcff_reinvestment(self):
        for r in forecast('expander')['rows']:self.assertAlmostEqual(r['fcff'],r['nopat']-r['invested_capital']+r['opening_capital'])
    def test_case_interest_uses_opening_debt(self):
        for r in forecast('expander')['rows']:self.assertAlmostEqual(r['interest'],r['opening_debt']*.06)
    def test_case_actual_shield_not_assumed_credit(self):
        r=forecast('expander','slowdown')['rows'][0];self.assertLess(r['pbt'],0);self.assertEqual(r['current_tax'],0);self.assertNotAlmostEqual(r['actual_interest_shield'],r['interest']*.2)
    def test_case_funding_explicit_and_nonnegative(self):
        r=forecast('expander')['rows'];self.assertGreater(sum(x['new_borrowing'] for x in r),0);self.assertTrue(all(x['cash']>=10-1e-8 for x in r));self.assertTrue(all(x['debt']>=0 for x in r))
if __name__=='__main__':unittest.main()
