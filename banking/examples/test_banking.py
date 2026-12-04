import unittest,json,hashlib,uuid,shutil
from pathlib import Path
from banking_core import *
from bankbench import generate,POLICIES
class Transactions(unittest.TestCase):
    def test_initial_identity(self):
        s=System();s.validate();self.assertEqual(s.banks['A'].assets(),700);self.assertEqual(s.banks['B'].assets(),600)
    def test_initial_aggregates(self):self.assertEqual(System().aggregates()['base'],230);self.assertEqual(System().aggregates()['broad'],1130)
    def test_loan_creates_deposit(self):
        s=System();r=s.execute('loan',100);self.assertEqual(r['delta_deposits'],100);self.assertEqual(r['delta_broad'],100);self.assertEqual(r['delta_reserves'],0)
    def test_lending_not_reserve_transfer(self):
        s=System();s.execute('loan',200);self.assertEqual(s.banks['A'].reserves,100)
    def test_loan_repayment_inverse(self):
        s=System();before=s.snapshot();s.execute('loan',100);s.execute('repay',100);self.assertEqual(s.snapshot(),before)
    def test_repay_destroys_money(self):self.assertEqual(System().execute('repay',20)['delta_broad'],-20)
    def test_interest_not_principal(self):
        s=System();s.execute('interest',3);self.assertEqual(s.banks['A'].loans,420);self.assertEqual(s.banks['A'].equity,83)
    def test_dividend_money(self):
        s=System();s.execute('dividend',2);self.assertEqual(s.banks['A'].equity,78);self.assertEqual(s.banks['A'].deposits,582)
    def test_dividend_not_unlimited(self):self.assertRaises(ValueError,System().execute,'dividend',81)
    def test_cross_bank_conservation(self):
        s=System();r=s.execute('transfer',70);self.assertEqual(r['delta_broad'],0);self.assertEqual(r['delta_base'],0);self.assertEqual(s.banks['B'].reserves,150)
    def test_cross_bank_not_overdraft(self):self.assertRaises(ValueError,System().execute,'transfer',101)
    def test_same_bank_rejected(self):self.assertRaises(ValueError,System().execute,'transfer',10,other='A')
    def test_cash_withdrawal_changes_form(self):
        s=System();r=s.execute('withdraw',20);self.assertEqual(r['delta_broad'],0);self.assertEqual(r['delta_base'],0);self.assertEqual(s.public_cash,70)
    def test_cash_deposit_inverse(self):
        s=System();before=s.snapshot();s.execute('withdraw',20);s.execute('cash_deposit',20);self.assertEqual(s.snapshot(),before)
    def test_cash_stock_constraint(self):self.assertRaises(ValueError,System().execute,'cash_deposit',51)
    def test_cb_loan_base_not_deposits(self):
        r=System().execute('cb_loan',20);self.assertEqual(r['delta_base'],20);self.assertEqual(r['delta_broad'],0)
    def test_cb_collateral(self):
        s=System();s.execute('cb_loan',90,haircut=.1);self.assertAlmostEqual(s.banks['A'].pledged,100)
    def test_cb_collateral_constraint(self):self.assertRaises(ValueError,System().execute,'cb_loan',163,haircut=.1)
    def test_cb_repayment_inverse(self):
        s=System();before=s.snapshot();s.execute('cb_loan',20);s.execute('cb_repay',20);self.assertEqual(s.snapshot(),before)
    def test_cb_pledge_release(self):
        s=System();s.execute('cb_loan',90);s.execute('cb_repay',45);self.assertAlmostEqual(s.banks['A'].pledged,50)
    def test_cb_refuses_nonpositive_equity(self):
        s=System();s.execute('writeoff',80);self.assertRaises(ValueError,s.execute,'cb_loan',1)
    def test_interbank_conservation(self):
        s=System();r=s.execute('interbank',10);self.assertEqual(r['delta_base'],0);self.assertEqual(r['delta_broad'],0);self.assertEqual(s.banks['A'].interbank_borrow,10);self.assertEqual(s.banks['B'].interbank_asset,10)
    def test_consolidation_eliminates(self):
        s=System();s.execute('interbank',10);a=s.aggregates();self.assertEqual(a['interbank_elimination'],10);self.assertEqual(a['external_assets'],a['external_liabilities']+a['equity'])
    def test_writeoff_not_deposit_destruction(self):
        s=System();r=s.execute('writeoff',100);self.assertEqual(r['delta_deposits'],0);self.assertEqual(s.banks['A'].equity,-20)
    def test_negative_equity_retained(self):
        s=System();s.execute('writeoff',100);s.validate();self.assertLess(s.banks['A'].equity,0)
    def test_sale_reserves_redistributed(self):
        s=System();r=s.execute('sale',40,price=.8);self.assertEqual(r['delta_reserves'],0);self.assertEqual(r['delta_broad'],-32);self.assertEqual(s.banks['A'].equity,72)
    def test_sale_buyer_funding(self):self.assertRaises(ValueError,System().execute,'sale',100,price=1)
    def test_encumbered_not_sold(self):
        s=System();s.execute('cb_loan',150);self.assertRaises(ValueError,s.execute,'sale',20)
    def test_qe_bank_asset_swap(self):
        r=System().execute('qe_bank',20);self.assertEqual(r['delta_base'],20);self.assertEqual(r['delta_broad'],0)
    def test_qe_nonbank_deposit(self):
        r=System().execute('qe_nonbank',20);self.assertEqual(r['delta_base'],20);self.assertEqual(r['delta_broad'],20)
    def test_qt_bank_inverse(self):
        s=System();before=s.snapshot();s.execute('qe_bank',20);s.execute('qt_bank',20);self.assertEqual(s.snapshot(),before)
    def test_qt_nonbank_inverse(self):
        s=System();before=s.snapshot();s.execute('qe_nonbank',20);s.execute('qt_nonbank',20);self.assertEqual(s.snapshot(),before)
    def test_qe_nonbank_inventory(self):self.assertRaises(ValueError,System().execute,'qe_nonbank',301)
    def test_transaction_atomic(self):
        s=System();s.execute('cb_loan',150);before=deepcopy(s.__dict__);self.assertRaises(ValueError,s.execute,'sale',100);self.assertEqual(s.__dict__,before)
    def test_unknown_event_atomic(self):
        s=System();before=s.snapshot();self.assertRaises(ValueError,s.execute,'unknown',10);self.assertEqual(s.snapshot(),before)
    def test_input_nan(self):self.assertRaises(ValueError,System().execute,'loan',float('nan'))
    def test_input_bool(self):self.assertRaises(ValueError,System().execute,'loan',True)
    def test_input_negative(self):self.assertRaises(ValueError,System().execute,'loan',-1)
    def test_unknown_bank(self):self.assertRaises(ValueError,System().execute,'loan',1,bank='Z')
    def test_detect_bad_bank(self):
        s=System();s.banks['A'].loans+=1;self.assertRaises(ValueError,s.validate)
    def test_detect_cb_counterpart(self):
        s=System();s.cb_reserves+=1;self.assertRaises(ValueError,s.validate)
class Metrics(unittest.TestCase):
    def test_ratio_zero(self):self.assertIsNone(ratio(10,0))
    def test_ratio_negative_denominator(self):self.assertIsNone(ratio(10,-1))
    def test_negative_numerator(self):self.assertEqual(ratio(-2,10),-.2)
    def test_lcr_cap(self):self.assertEqual(lcr(30,100,90),{'net_outflows':25,'ratio':1.2})
    def test_lcr_zero(self):self.assertIsNone(lcr(30,0,0)['ratio'])
    def test_lcr_no_inflow(self):self.assertEqual(lcr(30,100,0)['ratio'],.3)
    def test_lcr_invalid(self):self.assertRaises(ValueError,lcr,30,-100,0)
    def test_fisher(self):self.assertAlmostEqual(real_rate(.04,.03),.009708737864077666)
    def test_deflation_real_rate(self):self.assertGreater(real_rate(0,-.02),0)
    def test_inflation(self):self.assertAlmostEqual(inflation(100,105),.05)
    def test_zero_base_index(self):self.assertRaises(ValueError,inflation,0,105)
    def test_duration_units(self):self.assertEqual(duration_change(100,90,5,1,.01),-4.1)
    def test_monetary_aggregates(self):self.assertEqual(aggregate(10,20,30,40,100),{'m1a':60,'m1b':100,'m2':200})
    def test_net_settlement(self):
        v=settlement([('A','B',100),('B','C',80),('C','A',60)]);self.assertEqual(v['gross'],240);self.assertEqual(v['net_debits'],40);self.assertEqual(sum(v['net'].values()),0)
    def test_orderbook_partial(self):self.assertEqual(execute_buy([(100,10),(101,20)],40)['unfilled'],10)
    def test_orderbook_average(self):self.assertEqual(execute_buy([(101,20),(100,10)],25)['average'],100.6)
    def test_orderbook_zero(self):self.assertIsNone(execute_buy([(100,10)],0)['average'])
    def test_insurance_aggregation(self):self.assertEqual(insurance({'A':3500000,'B':500000}),{'covered':3500000,'excess':500000})
class Scenario(unittest.TestCase):
    def test_baseline_counts(self):
        s,shots=baseline();self.assertEqual(len(shots),13);self.assertEqual(len(s.history),12)
    def test_baseline_final(self):
        s,_=baseline();self.assertEqual(s.banks['A'].reserves,80);self.assertEqual(s.banks['A'].deposits,594);self.assertEqual(s.aggregates()['base'],295)
    def test_baseline_all_balanced(self):
        for p in baseline()[1]:
            self.assertAlmostEqual(p['central_bank']['residual'],0)
            for b in p['banks'].values():self.assertAlmostEqual(Bank(**b).residual(),0)
    def test_stress_unpaid_remains_deposit(self):
        v=stress(0,.5);self.assertAlmostEqual(v['remaining_deposits'],594-v['paid']);self.assertGreater(v['unmet'],0)
    def test_stress_all_cases_balanced(self):
        for loss in (0,.1,.25):
            for run in (.2,.5):
                for p in POLICIES:
                    v=stress(loss,run,p);self.assertAlmostEqual(v['identity_residual'],0,places=8);self.assertAlmostEqual(v['requested'],v['paid']+v['unmet'])
    def test_insolvent_not_hidden(self):self.assertTrue(stress(.25,.2,'central_bank_first')['insolvent'])
    def test_insolvent_no_cb_draw(self):self.assertEqual(stress(.25,.5,'central_bank_first')['new_cb_borrow'],0)
    def test_liquidity_not_solvency(self):
        v=stress(0,.5,'reserves_only');self.assertGreater(v['equity'],0);self.assertFalse(v['liquidity_met'])
    def test_cb_can_meet_small_run(self):self.assertTrue(stress(0,.2,'central_bank_first')['liquidity_met'])
    def test_no_invisible_funding(self):
        v=stress(0,.5,'reserves_only');self.assertEqual(v['new_cb_borrow'],0);self.assertEqual(v['sale_proceeds'],0);self.assertEqual(v['paid'],80)
    def test_fire_sale_equity_cost(self):
        v=stress(0,.5,'sell_first');self.assertAlmostEqual(v['equity'],81-v['fire_sale_loss'])
    def test_no_evidence_overwrite_and_hashes(self):
        root=Path(__file__).resolve().parent/'reports';root.mkdir(exist_ok=True);target=root/('test-'+uuid.uuid4().hex)
        try:
            s=generate(target);self.assertEqual(len(s['csv_rows']),10);self.assertEqual(len(s['results']),24);m=json.loads((target/'manifest.json').read_text());self.assertEqual(len(m),11)
            for name in ('summary.json','manifest.json'):self.assertNotIn(b'\r\n',(target/name).read_bytes())
            for name in s['csv_rows']:
                raw=(target/(name+'.csv')).read_bytes();self.assertGreater(raw.count(b'\r\n'),0);self.assertEqual(raw.count(b'\r\n'),raw.count(b'\n'))
            for n,h in m.items():self.assertEqual(hashlib.sha256((target/n).read_bytes()).hexdigest(),h)
            self.assertRaises(ValueError,generate,target)
        finally:
            assert target.resolve().is_relative_to(root.resolve())
            if target.exists():shutil.rmtree(target)
if __name__=='__main__':unittest.main()
