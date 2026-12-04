import unittest, json, hashlib, uuid, shutil
from contextlib import contextmanager
from pathlib import Path
from derivative_core import *
from hedgebench import generate, paths

@contextmanager
def temporary_output():
    base=Path(__file__).resolve().parent/'reports';base.mkdir(exist_ok=True)
    target=base/('test-'+uuid.uuid4().hex)
    target.mkdir()
    try:yield target
    finally:
        assert target.resolve().is_relative_to(base.resolve())
        shutil.rmtree(target)

class Pricing(unittest.TestCase):
    def test_atm_reference(self):self.assertAlmostEqual(bs_price(100,100,1,.03,.2),9.413403383853016,places=10)
    def test_parity(self):
        for s in (50,100,200):
            for q in (0,.03):self.assertAlmostEqual(bs_price(s,100,2,.04,.3,q)-bs_price(s,100,2,.04,.3,q,'put'),s*exp(-q*2)-100*exp(-.08),places=10)
    def test_homogeneity(self):self.assertAlmostEqual(bs_price(200,200,1,.03,.2),2*bs_price(100,100,1,.03,.2))
    def test_expiry(self):self.assertEqual(bs_price(110,100,0,.03,.2),10)
    def test_zero_vol(self):self.assertAlmostEqual(bs_price(100,100,1,.03,0),100-100*exp(-.03))
    def test_zero_vol_put(self):self.assertAlmostEqual(bs_price(90,100,1,.03,0,0,'put'),100*exp(-.03)-90)
    def test_monotone_spot(self):self.assertGreater(bs_price(110,100,1,.03,.2),bs_price(100,100,1,.03,.2))
    def test_monotone_vol(self):self.assertGreater(bs_price(100,100,1,.03,.3),bs_price(100,100,1,.03,.2))
    def test_bounds(self):
        for s in (50,100,150):self.assertTrue(max(s-100*exp(-.03),0)<=bs_price(s,100,1,.03,.2)<=s)
    def test_negative_rate(self):self.assertGreater(bs_price(100,100,1,-.02,.2,0,'put'),0)
    def test_invalid_spot(self):self.assertRaises(ValueError,bs_price,0,100,1,.03,.2)
    def test_invalid_sigma(self):self.assertRaises(ValueError,bs_price,100,100,1,.03,-.2)
    def test_invalid_kind(self):self.assertRaises(ValueError,bs_price,100,100,1,.03,.2,0,'other')
    def test_nan(self):self.assertRaises(ValueError,bs_price,float('nan'),100,1,.03,.2)
    def test_bool(self):self.assertRaises(ValueError,bs_price,True,100,1,.03,.2)
    def test_payoff(self):self.assertEqual(payoff(80,100,'put'),20)

class Sensitivities(unittest.TestCase):
    def test_delta_difference(self):
        for k in ('call','put'):
            d=(bs_price(100.001,100,1,.03,.2,.01,k)-bs_price(99.999,100,1,.03,.2,.01,k))/.002
            self.assertAlmostEqual(d,greeks(100,100,1,.03,.2,.01,k)['delta'],places=8)
    def test_gamma_difference(self):
        g=(bs_price(100.01,100,1,.03,.2)-2*bs_price(100,100,1,.03,.2)+bs_price(99.99,100,1,.03,.2))/.01**2
        self.assertAlmostEqual(g,greeks(100,100,1,.03,.2)['gamma'],places=8)
    def test_vega_difference(self):
        d=(bs_price(100,100,1,.03,.20001)-bs_price(100,100,1,.03,.19999))/.00002
        self.assertAlmostEqual(d,greeks(100,100,1,.03,.2)['vega'],places=6)
    def test_theta_calendar(self):
        d=(bs_price(100,100,.99999,.03,.2)-bs_price(100,100,1.00001,.03,.2))/.00002
        self.assertAlmostEqual(d,greeks(100,100,1,.03,.2)['theta'],places=6)
    def test_rho_difference(self):
        d=(bs_price(100,100,1,.030001,.2)-bs_price(100,100,1,.029999,.2))/.000002
        self.assertAlmostEqual(d,greeks(100,100,1,.03,.2)['rho'],places=6)
    def test_greek_units(self):
        g=greeks(100,100,1,.03,.2);self.assertEqual(g['vega_pp'],g['vega']*.01);self.assertEqual(g['rho_pp'],g['rho']*.01);self.assertEqual(g['theta_day'],g['theta']/365)
    def test_delta_parity(self):self.assertAlmostEqual(greeks(100,100,1,.03,.2,.02)['delta']-greeks(100,100,1,.03,.2,.02,'put')['delta'],exp(-.02))
    def test_gamma_parity(self):self.assertEqual(greeks(100,100,1,.03,.2)['gamma'],greeks(100,100,1,.03,.2,0,'put')['gamma'])
    def test_degenerate_greeks(self):self.assertTrue(all(v is None for v in greeks(100,100,0,.03,.2).values()))
    def test_pde(self):
        for kind in ('call','put'):
            g=greeks(100,100,1,.03,.2,.01,kind);self.assertAlmostEqual(g['theta']+(.03-.01)*100*g['delta']+.5*.2**2*100**2*g['gamma']-.03*bs_price(100,100,1,.03,.2,.01,kind),0,places=10)

class Numerical(unittest.TestCase):
    def test_crr_converges(self):self.assertAlmostEqual(binomial(100,100,1,.03,.2,steps=500),bs_price(100,100,1,.03,.2),delta=.005)
    def test_american_call(self):self.assertAlmostEqual(binomial(100,100,1,.03,.2,american=True),binomial(100,100,1,.03,.2))
    def test_american_put(self):self.assertGreater(binomial(100,100,1,.03,.2,kind='put',american=True),binomial(100,100,1,.03,.2,kind='put'))
    def test_exercise_floor(self):self.assertGreaterEqual(binomial(60,100,1,.03,.2,kind='put',american=True),40)
    def test_invalid_crr_probability(self):self.assertRaises(ValueError,binomial,100,100,1,1,.01)
    def test_invalid_steps(self):self.assertRaises(ValueError,binomial,100,100,1,.03,.2,0,0)
    def test_crr_expiry(self):self.assertEqual(binomial(110,100,0,.03,.2),10)
    def test_iv_roundtrip(self):
        for v in (.1,.2,.4):
            for k in ('call','put'):self.assertAlmostEqual(implied_vol(bs_price(100,100,1,.03,v,0,k),100,100,1,.03,0,k),v,places=10)
    def test_iv_lower(self):self.assertEqual(implied_vol(100-100*exp(-.03),100,100,1,.03),0)
    def test_iv_invalid_price(self):self.assertIsNone(implied_vol(1,100,100,1,.03))
    def test_iv_upper(self):self.assertIsNone(implied_vol(100,100,100,1,.03))
    def test_iv_expiry(self):self.assertIsNone(implied_vol(0,100,100,0,.03))
    def test_iv_bracket_limit(self):self.assertIsNone(implied_vol(99,100,100,1,.03))
    def test_mc_seed(self):self.assertEqual(monte_carlo(100,100,1,.03,.2,pairs=200),monte_carlo(100,100,1,.03,.2,pairs=200))
    def test_mc_bsm(self):
        v=monte_carlo(100,100,1,.03,.2);self.assertLess(abs(v['price']-bs_price(100,100,1,.03,.2)),4*v['se'])
    def test_mc_pair_standard_error(self):
        rng=Random(7);values=[]
        for _ in range(20):
            z=rng.gauss(0,1);values.append(exp(-.03)*(max(100*exp(.01+.2*z)-100,0)+max(100*exp(.01-.2*z)-100,0))/2)
        self.assertAlmostEqual(monte_carlo(100,100,1,.03,.2,pairs=20)['se'],stdev(values)/sqrt(20))
    def test_mc_zero(self):self.assertEqual(monte_carlo(100,100,0,.03,.2)['se'],0)

class Risk(unittest.TestCase):
    def test_forward_zero_at_inception(self):self.assertAlmostEqual(forward(100,1,.03,.01,forward(100,1,.03,.01)),0)
    def test_existing_forward_discount(self):self.assertAlmostEqual(forward(100,1,.03,0,100),(forward(100,1,.03)-100)*exp(-.03))
    def test_swap_zero(self):self.assertEqual(swap_value(100,.04,[.97,.94],[1,1],[.04,.04]),0)
    def test_swap_sign(self):self.assertGreater(swap_value(100,.04,[.97],[1],[.03]),0)
    def test_swap_alignment(self):self.assertRaises(ValueError,swap_value,100,.04,[.97],[],[.03])
    def test_hedge_ratio(self):self.assertEqual(hedge_ratio([2,4,6],[1,2,3]),2)
    def test_zero_hedge_variance(self):self.assertIsNone(hedge_ratio([1,2],[0,0]))
    def test_fractional_tail(self):self.assertEqual(var_es([-5,0,5,10,40],.75),{'var':10,'es':34})
    def test_atom_boundary(self):self.assertAlmostEqual(var_es([-5,0,5,10,40],.8)['es'],40)
    def test_all_gains(self):self.assertLess(var_es([-10,-8,-6,-4,-2],.95)['es'],0)
    def test_weighted(self):self.assertEqual(var_es([0,10],.5,[.9,.1]),{'var':0,'es':2})
    def test_loss_translation(self):self.assertAlmostEqual(var_es([1,2,3],.8)['es']+5,var_es([6,7,8],.8)['es'])
    def test_invalid_weights(self):self.assertRaises(ValueError,var_es,[1,2],.95,[.2,.3])
    def test_normal_degenerate(self):self.assertEqual(normal_risk(-2,0),{'var':-2,'es':-2})
    def test_normal_tail(self):self.assertGreater(normal_risk(0,10)['es'],normal_risk(0,10)['var'])
    def test_cva(self):self.assertAlmostEqual(cva([.97,.94],[10,12],[.01,.02],.6),.19356)
    def test_cva_cumulative_pd(self):self.assertRaises(ValueError,cva,[1,1],[10,10],[.6,.6],.6)

class Ledgers(unittest.TestCase):
    def test_wealth_identity(self):
        for p in paths().values():
            for policy in ('unhedged','static_delta','scheduled_delta'):
                for row in hedge_path(p,policy)['ledger']:self.assertAlmostEqual(row['identity_residual'],0,places=10)
    def test_initial_fee(self):
        v=hedge_path(paths()['rally']);self.assertAlmostEqual(v['initial_wealth'],-v['initial_fee'])
    def test_final_liquidation(self):
        r=hedge_path(paths()['rally'])['ledger'][-1];self.assertEqual(r['shares'],0);self.assertEqual(r['liability'],0);self.assertGreater(r['settlement'],0)
    def test_unhedged_cash(self):
        p=paths()['rally'];v=hedge_path(p,'unhedged',0);self.assertAlmostEqual(v['final_pnl'],v['premium']*exp(.03)-payoff(p[-1],100))
    def test_costs_financed(self):self.assertLess(hedge_path(paths()['whipsaw'],fee=.0025)['final_pnl'],hedge_path(paths()['whipsaw'],fee=0)['final_pnl'])
    def test_no_lookahead(self):
        a=paths()['rally'];b=a[:];b[-1]=200
        self.assertEqual(hedge_path(a)['ledger'][:-1],hedge_path(b)['ledger'][:-1])
    def test_borrowing_visible(self):self.assertGreater(hedge_path(paths()['rally'])['max_assumed_borrowing'],0)
    def test_margin_identity(self):
        for r in margin_path(paths()['jump'],5):self.assertAlmostEqual(r['identity_residual'],0,places=10)
    def test_unfunded_close(self):
        r=margin_path([100,80,90],0);self.assertGreater(r[0]['unmet'],0);self.assertFalse(r[0]['active']);self.assertEqual(r[1]['variation'],0);self.assertGreater(r[0]['payable_gap'],0)
    def test_maintenance_equality(self):self.assertEqual(margin_path([100,97,100],0)[0]['requested'],0)
    def test_topup_is_transfer(self):
        r=margin_path([100,96,100],5)[0];self.assertEqual(r['paid'],4);self.assertEqual(r['wealth'],11)
    def test_evidence_manifest_and_dimensions(self):
        with temporary_output() as d:
            s=generate(d);self.assertEqual(s['csv_rows']['ledger'],288);self.assertEqual(len(s['results']),24)
            m=json.loads((Path(d)/'manifest.json').read_text());self.assertEqual(len(m),11)
            for name,h in m.items():self.assertEqual(hashlib.sha256((Path(d)/name).read_bytes()).hexdigest(),h)
    def test_no_evidence_overwrite(self):
        with temporary_output() as d:
            generate(d);self.assertRaises(ValueError,generate,d)

if __name__=='__main__':unittest.main()
