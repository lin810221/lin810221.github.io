"""Independent dimensional, no-arbitrage, funding and accounting checks."""
import csv
import hashlib
import json
import math
import uuid
import unittest
from contextlib import contextmanager
from pathlib import Path

import fx_core as m
from fxbench import (FORWARD_STRIKE, RD, RF, SOURCES, generate, run_case)
from run_examples import INPUTS, run


@contextmanager
def temporary():
    # Retain generated test evidence under excluded reports; portable on managed Windows.
    base=Path(__file__).with_name('reports');base.mkdir(exist_ok=True)
    path=base/('test-'+uuid.uuid4().hex);path.mkdir()
    yield path


class Quotes(unittest.TestCase):
    def test_reject_nonfinite(self):
        for x in (float('nan'),float('inf'),True,'30'):
            with self.subTest(x=x),self.assertRaises(ValueError): m.quote(x,31)
    def test_reject_crossed(self):
        with self.assertRaises(ValueError): m.quote(31,30)
    def test_reject_nonpositive(self):
        for x in (0,-1):
            with self.assertRaises(ValueError): m.quote(x,30)
    def test_inverse_swaps_sides(self):
        self.assertEqual(m.inverse(2,4),(.25,.5))
    def test_double_inverse(self):
        b,a=m.inverse(*m.inverse(29.95,30.05));self.assertAlmostEqual(b,29.95);self.assertAlmostEqual(a,30.05)
    def test_sell_uses_bid(self): self.assertEqual(m.convert(100,29,31),2900)
    def test_buy_uses_ask(self): self.assertEqual(m.convert(3100,29,31,'domestic_to_foreign'),100)
    def test_fee_output_currency(self): self.assertEqual(m.convert(100,29,31,fee=10),2890)
    def test_fee_not_negative_proceeds(self):
        with self.assertRaises(ValueError): m.convert(1,29,31,fee=30)
    def test_round_trip_loses_spread(self): self.assertAlmostEqual(m.convert(m.convert(100,29,31),29,31,'domestic_to_foreign'),100*29/31)
    def test_multiply_cross(self): self.assertEqual(m.cross(2,3,4,5),(8,15))
    def test_divide_cross_swaps_denominator(self): self.assertEqual(m.divide_cross(2,3,4,5),(.4,.75))
    def test_triangle_consistent_spreads(self): self.assertTrue(all(v<1 for v in m.triangle(29.95,30.05,1.099,1.101,32.95,33.05)))
    def test_triangle_one_profitable_direction(self):
        a,b=m.triangle(2,2,3,3,7,7);self.assertGreater(a,1);self.assertLess(b,1)
    def test_inverse_percentage_asymmetry(self):
        a,b=m.quote_returns(30,33);self.assertAlmostEqual(a,.1);self.assertAlmostEqual(b,-1/11)


class Parity(unittest.TestCase):
    def test_equal_rates_forward_equals_spot(self):
        for mode in ('simple','continuous'):self.assertAlmostEqual(m.forward(30,.04,.04,2,mode),30)
    def test_simple_replicated_cashflows(self):self.assertAlmostEqual(m.forward(30,.03,.01,1,'simple')*1.01,30*1.03)
    def test_continuous_replication(self):self.assertAlmostEqual(m.forward(30,.03,.01,2)*math.exp(.02),30*math.exp(.06))
    def test_zero_tenor(self):self.assertEqual(m.forward(30,.03,.01,0),30)
    def test_negative_rate_allowed(self):self.assertLess(m.forward(30,-.01,.02,1),30)
    def test_nonpositive_simple_factor(self):
        with self.assertRaises(ValueError):m.forward(30,-.5,.02,2,'simple')
    def test_executable_band_contains_mid(self):
        lo,hi=m.parity_band(29.95,30.05,.03,.04,.01,.02,1)
        self.assertLess(lo,m.forward(30,.03,.01,1,'simple'));self.assertGreater(hi,m.forward(30,.03,.01,1,'simple'))
    def test_inconsistent_borrow_lend(self):
        with self.assertRaises(ValueError):m.parity_band(29,31,.04,.03,.01,.02,1)
    def test_basis_roundtrip_sign_and_units(self):
        for b in (-.02,0,.02):self.assertAlmostEqual(m.declared_basis(30,30*(1.03+b)/1.01,.03,.01,1),b)
    def test_basis_zero_tenor_rejected(self):
        with self.assertRaises(ValueError):m.declared_basis(30,30,.03,.01,0)
    def test_covered_return_equals_domestic(self):self.assertAlmostEqual(m.covered_return(30,30*1.03/1.01,.01,1),.03)
    def test_new_forward_zero_pv(self):self.assertAlmostEqual(m.forward_value(30,m.forward(30,.03,.01,1),.03,.01,1,100),0)
    def test_old_forward_long_short(self):
        v=m.forward_value(36,30,.03,.01,.5,100);self.assertGreater(v,0);self.assertEqual(v,-m.forward_value(36,30,.03,.01,.5,100,'short'))
    def test_forward_expiry_payoff(self):self.assertEqual(m.forward_value(36,30,.03,.01,0,100),600)
    def test_physical_short_receipts(self):self.assertEqual(m.physical_export(60,100,30,35,36),(1560,1440,40))
    def test_physical_full_receipt_fixed_cash(self):self.assertEqual(m.physical_export(100,100,30,35,36),(3000,0,0))
    def test_cash_settlement_currency_conversion(self):self.assertEqual(m.cash_settlement(100,30,40),-1000);self.assertEqual(m.cash_settlement(100,30,40,'foreign'),-25)


class PricingAndMacro(unittest.TestCase):
    def test_put_call_parity(self):
        for s in (1,24,30,45,1000):
            c=m.option_price(s,30,.03,.01,1,.2,'call');p=m.option_price(s,30,.03,.01,1,.2,'put')
            self.assertAlmostEqual(c-p,s*math.exp(-.01)-30*math.exp(-.03))
    def test_option_expiry(self):self.assertEqual(m.option_price(24,30,.03,.01,0,.2),6)
    def test_zero_volatility_discounted_payoff(self):self.assertAlmostEqual(m.option_price(24,30,.03,.01,1,0),30*math.exp(-.03)-24*math.exp(-.01))
    def test_put_monotone_spot(self):self.assertGreater(m.option_price(24,30,.03,.01,1,.2),m.option_price(36,30,.03,.01,1,.2))
    def test_option_nonnegative_deep_tails(self):
        for s in (.01,10000):
            for k in ('put','call'):self.assertGreaterEqual(m.option_price(s,30,.03,.01,1,.2,k),0)
    def test_relative_ppp(self):self.assertAlmostEqual(m.relative_ppp(30,.10,.02),30*1.10/1.02)
    def test_ppp_not_price_level_ratio(self):self.assertEqual(m.relative_ppp(30,.02,.02),30)
    def test_real_index_base(self):self.assertEqual(m.real_index(30,30,1,1),100)
    def test_real_index_ppp_consistency(self):self.assertAlmostEqual(m.real_index(m.relative_ppp(30,.1,.02),30,1.1,1.02),100)
    def test_effective_index_direction(self):
        n,r=m.effective_index([1.1,1.1],[.6,.4]);self.assertAlmostEqual(n,100/1.1);self.assertEqual(n,r)
    def test_effective_weights_rejected(self):
        with self.assertRaises(ValueError):m.effective_index([1,1],[.6,.6])
    def test_effective_real_prices(self):
        n,r=m.effective_index([1,1],[.5,.5],1.1,[1,1]);self.assertEqual(n,100);self.assertAlmostEqual(r,110)
    def test_domestic_return_includes_interaction(self):self.assertAlmostEqual(m.domestic_return(.05,30,33),.155)
    def test_niip_negative_not_clipped(self):self.assertEqual(m.niip(100,150,30,200),-1700)
    def test_niip_valuation_not_flow(self):self.assertEqual(m.niip(100,150,33,200)-m.niip(100,150,30,200),-150)
    def test_bop_sign_convention(self):self.assertEqual(m.bop_residual(10,2,15,3),0)
    def test_reserve_months(self):self.assertEqual(m.reserve_months(100,20),5)
    def test_reserve_denominator_positive(self):
        with self.assertRaises(ValueError):m.reserve_months(100,0)


class CaseAccounting(unittest.TestCase):
    def test_all_36_monthly_identities(self):
        for s in (24,30,36,45):
            for a in (100,60,0):
                for p in ('unhedged','forward','put'):
                    with self.subTest(s=s,a=a,p=p):
                        result,rows=run_case(s,a,p)
                        self.assertEqual(len(rows),13);self.assertLess(result['max_identity_residual'],1e-7)
                        self.assertAlmostEqual(result['net_value'],result['cash']-result['loan_debt']-result['trade_payable'])
                        for r in rows:
                            self.assertGreaterEqual(r['cash'],-1e-8);self.assertLessEqual(r['loan_principal'],500+1e-8)
                            self.assertGreaterEqual(r['loan_debt']+1e-8,r['loan_principal'])
    def test_unhedged_no_financing(self):
        result,rows=run_case(36,60,'unhedged');self.assertAlmostEqual(result['cash'],60*35.95)
        self.assertTrue(all(r['loan_debt']==r['derivative_mark']==r['collateral']==0 for r in rows))
    def test_zero_receipts_unhedged_zero(self):self.assertEqual(run_case(45,0,'unhedged')[0]['net_value'],0)
    def test_shortfall_closes_immediately(self):
        result,rows=run_case(45,60,'forward',100)
        self.assertEqual(result['status'],'closed_on_shortfall');self.assertGreater(result['total_unfunded'],0)
        step=result['closed_step'];self.assertGreater(rows[step]['unfunded_call'],0)
        self.assertTrue(all(not r['active'] and r['derivative_mark']==0 for r in rows[step:]))
    def test_closed_hedge_not_reinstated(self):
        result,rows=run_case(45,60,'forward',100)
        self.assertEqual(rows[-1]['derivative_cash_due'],0);self.assertGreater(result['total_exit_cost'],0)
    def test_unpaid_close_remains_obligation(self):
        result,rows=run_case(45,0,'forward',100)
        self.assertGreater(result['trade_payable'],0);self.assertGreater(result['terminal_unpaid'],0);self.assertLess(result['net_value'],0)
    def test_interest_is_not_new_cash_draw(self):
        _,rows=run_case(45,0,'forward',100)
        self.assertTrue(any(r['loan_debt']>r['loan_principal'] for r in rows[1:]));self.assertLessEqual(max(r['loan_principal'] for r in rows),100)
    def test_too_small_initial_facility_not_opened(self):
        for p in ('forward','put'):
            result,rows=run_case(45,60,p,0);self.assertEqual(result['status'],'not_opened')
            self.assertEqual(result['net_value'],run_case(45,60,'unhedged',0)[0]['net_value'])
            self.assertTrue(all(r['derivative_mark']==0 for r in rows))
    def test_put_loss_limited_to_financed_premium(self):
        result,rows=run_case(45,0,'put',500)
        self.assertEqual(result['trade_payable'],0);self.assertLess(result['net_value'],0)
        self.assertAlmostEqual(result['loan_debt'],rows[0]['loan_debt']*math.exp(.05))
    def test_put_upfront_cost_is_ask_spread(self):self.assertAlmostEqual(run_case(30,100,'put')[0]['initial_cost'],3)
    def test_forward_initial_cost_is_discounted_spread(self):self.assertAlmostEqual(run_case(30,100,'forward')[0]['initial_cost'],8*math.exp(-RD))
    def test_ample_facility_terminal_forward_payoff(self):
        result,rows=run_case(36,100,'forward',5000)
        self.assertEqual(result['status'],'settled');self.assertAlmostEqual(rows[-1]['derivative_cash_due'],100*(FORWARD_STRIKE-36))
    def test_path_can_call_margin_even_near_start_quote(self):
        _,rows=run_case(30,100,'forward',5000);self.assertTrue(any(r['margin_call']>0 for r in rows[1:12]))
    def test_all_obligations_paid_when_funded(self):
        result,_=run_case(24,100,'forward',5000);self.assertEqual(result['terminal_unpaid'],0)
    def test_unknown_policy_rejected(self):
        with self.assertRaises(ValueError):run_case(30,100,'perfect_hindsight')


class Reproducibility(unittest.TestCase):
    def test_twenty_examples_offline_and_finite(self):
        self.assertEqual(len(INPUTS),20)
        for name in INPUTS:self.assertNotIn('NaN',json.dumps(run(name),allow_nan=False))
    def test_generated_evidence_dimensions(self):
        with temporary() as d:
            s=generate(d);self.assertEqual(s['csv_rows']['ledger.csv'],468);self.assertEqual(len(s['results']),36)
            self.assertEqual(len(s['csv_rows']),10);self.assertEqual(s['csv_rows']['funding.csv'],15)
    def test_output_newline_contract_and_manifest(self):
        with temporary() as d:
            generate(d);p=Path(d);manifest=json.loads((p/'manifest.json').read_text())
            self.assertEqual(len(manifest),11)
            for name,digest in manifest.items():
                raw=(p/name).read_bytes();self.assertEqual(hashlib.sha256(raw).hexdigest(),digest)
                if name.endswith('.csv'):self.assertEqual(raw.count(b'\n'),raw.count(b'\r\n'))
                else:self.assertNotIn(b'\r',raw)
    def test_five_source_hashes_normalized_lf(self):
        with temporary() as d:
            s=generate(d)
            for name in SOURCES:self.assertEqual(s['source_sha256_lf'][name],hashlib.sha256(Path(__file__).with_name(name).read_bytes().replace(b'\r\n',b'\n')).hexdigest())
    def test_repeat_run_byte_identical(self):
        with temporary() as a,temporary() as b:
            generate(a);generate(b)
            for p in Path(a).iterdir():self.assertEqual(p.read_bytes(),(Path(b)/p.name).read_bytes())
            with self.assertRaises(FileExistsError):generate(a)


if __name__=='__main__':unittest.main()
