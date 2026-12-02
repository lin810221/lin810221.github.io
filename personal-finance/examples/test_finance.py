"""Analytic identities and financial boundary behavior, independent of presentation."""
import math,unittest
from finance_core import *

class FinanceTests(unittest.TestCase):
    def test_snapshot_negative(self):self.assertEqual(net_worth([10],[20]),-10)
    def test_internal_transfer(self):self.assertEqual(net_worth([30,70],[20]),net_worth([50,50],[20]))
    def test_budget_conservation(self):
        r=budget(50000,30000,5000,8000,5000);self.assertEqual(r['unassigned'],2000);self.assertEqual(r['saving_rate'],.1)
    def test_zero_income_ratio(self):self.assertIsNone(budget(0,10,0,0,0)['saving_rate'])
    def test_budget_gap_preserved(self):self.assertEqual(budget(100,90,20,0,0)['unassigned'],-10)
    def test_compound_closed_form(self):self.assertAlmostEqual(compound(100,0,.03,20)[-1]['balance'],100*1.03**20)
    def test_compound_zero(self):self.assertEqual(compound(100,10,0,12)[-1]['balance'],220)
    def test_compound_due(self):
        x=compound(0,10,.03,12)[-1]['balance'];y=compound(0,10,.03,12,True)[-1]['balance'];self.assertAlmostEqual(y,x*1.03)
    def test_compound_paid_growth(self):
        for r in compound(50,10,-.02,20):self.assertAlmostEqual(r['balance'],r['paid']+r['growth'])
    def test_zero_period(self):self.assertEqual(compound(50,10,.1,0)[-1]['balance'],50)
    def test_present_zero_rate(self):self.assertEqual(annuity_pv(10,0,30),300)
    def test_present_closed_form(self):self.assertAlmostEqual(annuity_pv(10,.02,30),10*(1-1.02**-30)/.02)
    def test_goal_attainment(self):
        for r in [0,.01,-.01]:
            c=goal_contribution(1000,100,r,24);self.assertAlmostEqual(compound(100,c,r,24)[-1]['balance'],1000)
    def test_goal_already_funded(self):self.assertEqual(goal_contribution(100,200,0,12),0)
    def test_real_rate_identity(self):self.assertAlmostEqual((1+real_rate(.03,.02))*1.02,1.03)
    def test_effective_rate(self):self.assertAlmostEqual(effective_rate(.12,12),1.01**12-1)
    def test_zero_interest_loan(self):self.assertEqual(loan(120000,0,12)['regular'],10000)
    def test_loan_principal_conservation(self):
        r=loan(120000,.12,12);self.assertAlmostEqual(sum(v['principal'] for v in r['rows']),120000);self.assertAlmostEqual(r['rows'][-1]['balance'],0)
    def test_loan_interest_identity(self):
        r=loan(120000,.12,12);self.assertAlmostEqual(sum(v['payment'] for v in r['rows'])-120000,r['interest'])
    def test_loan_extra_reduces(self):
        a=loan(120000,.12,36);b=loan(120000,.12,36,1000);self.assertLess(b['interest'],a['interest']);self.assertLess(b['months'],a['months'])
    def test_loan_longer_cost(self):self.assertGreater(loan(120000,.12,36)['interest'],loan(120000,.12,12)['interest'])
    def test_loan_zero_principal(self):self.assertEqual(loan(0,.1,12)['rows'],[])
    def test_cost_recovers_contract_rate(self):
        p=loan(120000,.12,12);r=borrowing_cost(120000,[v['payment'] for v in p['rows']]);self.assertAlmostEqual(r['monthly'],.01)
    def test_fee_raises_cost(self):
        p=[v['payment'] for v in loan(120000,.12,12)['rows']];self.assertGreater(borrowing_cost(117000,p)['monthly'],.01)
    def test_zero_cost(self):self.assertEqual(borrowing_cost(120,[10]*12)['effective_annual'],0)
    def test_runway_gap(self):self.assertEqual(runway(120000,30000,10000,30000)['months'],4.5)
    def test_immediate_gap_even_if_no_monthly_gap(self):
        r=runway(10000,10000,20000,20000);self.assertEqual(r['initial_shortfall'],10000);self.assertIsNone(r['months'])
    def test_deposit_grouping(self):
        r=deposit_cover({'A':[1800000,1400000]})[0];self.assertEqual(r['covered'],3000000);self.assertEqual(r['above_limit'],200000)
    def test_deposit_split_same_bank(self):self.assertEqual(deposit_cover({'A':[1000000,2000000]}),deposit_cover({'A':[3000000]}))
    def test_tax_worked_example(self):self.assertEqual(tax_net(1000000)['tax'],77300)
    def test_tax_boundaries(self):
        for boundary in BRACKETS:
            self.assertAlmostEqual(tax_net(boundary+.01)['tax']-tax_net(boundary)['tax'],.01*RATES[BRACKETS.index(boundary)+1],places=7)
    def test_tax_zero(self):self.assertIsNone(tax_net(0)['average']);self.assertEqual(tax_net(0)['tax'],0)
    def test_tax_year_map(self):
        self.assertEqual(tax_net(1000000,2027)['filing_year'],2028);self.assertEqual(tax_net(1000000,2026)['tax'],tax_net(1000000,2027)['tax'])
    def test_tax_shortcut(self):
        for x,r,k in [(1000000,.12,42700),(2000000,.2,153100),(3000000,.3,430100),(6000000,.4,949100)]:self.assertAlmostEqual(tax_net(x)['tax'],x*r-k)
    def test_total_return(self):self.assertAlmostEqual(total_return(100,95,10,1),.04)
    def test_distribution_no_free_return(self):self.assertEqual(total_return(100,90,10),0)
    def test_perfect_correlation(self):self.assertAlmostEqual(two_asset(.5,.2,.2,1),.2)
    def test_perfect_hedge_given_parameters(self):self.assertAlmostEqual(two_asset(.5,.2,.2,-1),0)
    def test_uncorrelated(self):self.assertAlmostEqual(two_asset(.5,.2,.2,0),math.sqrt(.02))
    def test_rebalance_conservation(self):
        for c in [0,50000,200000]:self.assertAlmostEqual(sum(rebalance([600000,400000],[.5,.5],c)['trades']),c)
    def test_cash_only_rebalance(self):self.assertEqual(rebalance([600000,400000],[.5,.5],200000)['sale_needed'],0)
    def test_insurance_gap(self):self.assertEqual(insurance_gap(300000,10,0,1000000,0,500000),3500000)
    def test_insurance_floored(self):self.assertEqual(insurance_gap(0,0,0,0,0,10),0)
    def test_sequence_risk(self):
        a=retirement(100,[-.2,.25],10);b=retirement(100,[.25,-.2],10);self.assertEqual(a[-1]['balance'],77.5);self.assertEqual(b[-1]['balance'],82)
    def test_no_flow_order_invariance(self):self.assertAlmostEqual(retirement(100,[-.2,.25],0)[-1]['balance'],retirement(100,[.25,-.2],0)[-1]['balance'])
    def test_retirement_unmet(self):
        r=retirement(5,[0,0],10);self.assertEqual([x['unmet'] for x in r],[5,10]);self.assertEqual(r[-1]['balance'],0)
    def test_retirement_inflation(self):self.assertEqual(retirement(100,[0,0],10,.1)[1]['required'],11)
    def test_housing_matched_start(self):
        r=housing(100,.3,0,1,0,0,0,0,0,0,10)[0];self.assertAlmostEqual(r['owner_wealth'],r['renter_wealth'])
    def test_housing_loan_not_free(self):
        r=housing(100,.3,.1,1,0,0,0,0,0,0,10)[0];self.assertGreater(r['renter_wealth'],r['owner_wealth'])
    def test_stress_cash_conservation(self):
        rows=stress_cash(80000,48000,28000,6000,8000,lost_months=3,shock=100000,shock_month=4,inflation=.02)
        for r in rows:self.assertAlmostEqual(r['opening']+r['income']-r['outflow'],r['closing'])
        self.assertLess(min(r['closing'] for r in rows),0)
    def test_stress_no_implicit_borrowing(self):
        rows=stress_cash(0,0,10,0,0,months=2);self.assertEqual([r['closing'] for r in rows],[-10,-20]);self.assertEqual(rows[-1]['unfunded'],20)
    def test_invalid_financial_domains(self):
        for fn,args in [(payment,[1,-.1,12]),(compound,[1,1,-1,12]),(goal_contribution,[1,1,0,0]),(two_asset,[.5,.2,.2,1.1]),(rebalance,[[1,2],[.4,.4]]),(total_return,[0,1]),(borrowing_cost,[100,[50]]),(tax_net,[100,2025]),(number,[float('nan')]),(count,[True])]:
            with self.subTest(function=fn.__name__),self.assertRaises(ValueError):fn(*args)
if __name__=='__main__':unittest.main()
