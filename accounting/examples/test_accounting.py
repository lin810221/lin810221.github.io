"""Accounting identities, atomic journal behavior, classifications and boundaries."""
import unittest
from accounting_core import *
from ledgerlab import case
class AccountingTests(unittest.TestCase):
    def test_exact_cents(self):self.assertEqual(cents('12.34'),1234)
    def test_invalid_money(self):
        for v in [True,-1,'NaN',.001]:
            with self.subTest(v=v),self.assertRaises(ValueError):cents(v)
    def test_owner_not_revenue(self):
        l=Ledger();l.post('a',1,'capital',[('Cash',100,0),('Capital',0,100)],'F');self.assertEqual(l.statements()['net_income'],0)
    def test_loan_not_revenue(self):
        l=Ledger();l.post('a',1,'loan',[('Cash',100,0),('Loan',0,100)],'F');self.assertEqual(l.statements()['liabilities'],100)
    def test_unbalanced_atomic(self):
        l=Ledger()
        with self.assertRaises(ValueError):l.post('a',1,'bad',[('Cash',100,0),('Capital',0,99)],'F')
        self.assertEqual(sum(abs(v) for v in l.balances.values()),0);self.assertFalse(l.entries)
    def test_unknown_account_atomic(self):
        l=Ledger()
        with self.assertRaises(ValueError):l.post('a',1,'bad',[('Cash',100,0),('Unknown',0,100)],'F')
        self.assertEqual(l.balance('Cash'),0)
    def test_reject_duplicate(self):
        l=Ledger();lines=[('Cash',100,0),('Capital',0,100)];l.post('a',1,'capital',lines,'F')
        with self.assertRaises(ValueError):l.post('a',1,'duplicate',lines,'F')
        self.assertEqual(l.balance('Cash'),10000)
    def test_cash_category_required(self):
        with self.assertRaises(ValueError):Ledger().post('a',1,'missing',[('Cash',100,0),('Capital',0,100)])
    def test_non_cash_not_cash_flow(self):
        with self.assertRaises(ValueError):Ledger().post('a',1,'bad',[('Inventory',100,0),('AP',0,100)],'O')
    def test_no_both_sides_line(self):
        with self.assertRaises(ValueError):Ledger().post('a',1,'bad',[('Cash',1,1)])
    def test_prepaid_consumption_no_cash(self):
        l=Ledger();l.post('a',1,'consume',[('RentExpense',60,0),('Prepaid',0,60)]);self.assertEqual(l.cashflows(1)['O'],0)
    def test_adjusted_equation(self):
        for s in case()['statements']:self.assertEqual(s['balance_residual'],0)
    def test_cash_three_categories(self):
        for s in case()['statements']:self.assertAlmostEqual(s['opening_cash']+s['cfo']+s['cfi']+s['cff'],s['cash'])
    def test_cfo_direct_indirect(self):
        d=case()
        for s,b in zip(d['statements'],d['bridge']):self.assertAlmostEqual(s['cfo'],b['cfo'])
    def test_period_one_known_statements(self):
        s=case()['statements'][0];self.assertEqual((s['net_income'],s['cash'],s['cfo']),(175200,1245000,125000))
    def test_period_two_known_statements(self):
        s=case()['statements'][1];self.assertEqual((s['net_income'],s['cash'],s['cfo']),(266736,1270000,305000))
    def test_temporary_accounts_closed(self):
        b=case()['closing_balances']
        for a,(kind,normal) in ACCOUNTS.items():
            if kind in ('revenue','expense') or a=='Dividends':self.assertEqual(b[a],0)
    def test_retained_rollforward(self):self.assertEqual(case()['closing_balances']['Retained'],-341936)
    def test_allowance_writeoff_reestimate(self):self.assertEqual(case()['closing_balances']['Allowance'],-8580)
    def test_slow_receipts_not_faked_profit(self):
        a=case()['statements'][0];b=case(350000,550000)['statements'][0];self.assertEqual(a['cfo']-b['cfo'],100000);self.assertLess(b['net_income'],a['net_income'])
    def test_allocation_conserves_price(self):self.assertAlmostEqual(sum(revenue_allocation(1000,[800,400])),1000)
    def test_allocation_relative(self):self.assertAlmostEqual(revenue_allocation(1000,[800,400])[0],2000/3)
    def test_allocation_zero_total(self):
        with self.assertRaises(ValueError):revenue_allocation(1,[0,0])
    def test_depreciation_total(self):self.assertEqual(straight_line(100,10,3,3),90)
    def test_depreciation_fraction(self):self.assertEqual(straight_line(240000,0,5,.5),24000)
    def test_depreciation_bad_residual(self):
        with self.assertRaises(ValueError):straight_line(100,200,5)
    def test_impairment_higher_recovery(self):self.assertEqual(impairment(100,70,80),{'recoverable':80,'loss':20,'closing':80})
    def test_no_negative_impairment(self):self.assertEqual(impairment(100,120,110)['loss'],0)
    def test_allowance_debit_existing(self):self.assertEqual(allowance_adjustment(286000,.03,-1000)['adjustment'],9580)
    def test_allowance_reversal(self):self.assertEqual(allowance_adjustment(100,.01,5)['adjustment'],-4)
    def test_fifo_cost_conservation(self):
        r=inventory([(100,10),(100,14)],120);self.assertEqual((r['cogs'],r['ending']),(1280,1120));self.assertEqual(r['cogs']+r['ending'],r['available_cost'])
    def test_average_cost_conservation(self):
        r=inventory([(100,10),(100,14)],120,'average');self.assertEqual((r['cogs'],r['ending']),(1440,960))
    def test_inventory_insufficient(self):
        with self.assertRaises(ValueError):inventory([(1,10)],2)
    def test_nrv_after_costs(self):self.assertEqual(nrv(100,110,5,15)['carrying'],90)
    def test_effective_interest_not_coupon(self):self.assertEqual(amortized_debt(95000,.06,5000)['closing'],95700)
    def test_zero_rate_lease(self):self.assertEqual(lease_pv(100,0,3),300)
    def test_lease_first_period(self):self.assertAlmostEqual(lease_pv(100,.05,1),100/1.05)
    def test_dupont_identity(self):
        r=dupont(100,1000,500,250);self.assertAlmostEqual(r['margin']*r['turnover']*r['leverage'],r['roe'])
    def test_negative_equity_undefined(self):self.assertIsNone(dupont(100,1000,500,-1)['roe'])
    def test_cycle_denominator(self):
        r=cash_cycle(100,1000,120,600,80,640);self.assertAlmostEqual(r['dpo'],45.625);self.assertAlmostEqual(r['ccc'],r['dso']+r['dio']-r['dpo'])
    def test_zero_sales_ratio(self):self.assertIsNone(ratio(100,0));self.assertIsNone(cash_cycle(1,0,1,1,1,1)['ccc'])
    def test_internal_profit_eliminated(self):self.assertEqual(consolidated_inventory(150,100,.4),{'unrealized_profit':20,'group_inventory':40})
if __name__=='__main__':unittest.main()
