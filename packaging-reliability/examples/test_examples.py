"""Independent identities, conservation, likelihood optimality and bad input tests."""
import math,unittest
from package_core import *


class PackageModelsTests(unittest.TestCase):
    def test_wire_known_geometry(self):self.assertAlmostEqual(wire_resistance(1,2,math.pi),1)
    def test_wire_diameter_square(self):self.assertAlmostEqual(wire_resistance(diameter=50e-6)*4,wire_resistance())
    def test_wire_bad(self):
        for x in [0,-1,math.nan,math.inf]:
            with self.assertRaises(ValueError):wire_resistance(diameter=x)
    def test_bounce(self):self.assertAlmostEqual(inductive_bounce(),.1)
    def test_bounce_sign(self):self.assertLess(inductive_bounce(delta_current=-.1),0)
    def test_bounce_time(self):
        with self.assertRaises(ValueError):inductive_bounce(rise_time=0)
    def test_tim(self):self.assertAlmostEqual(slab_resistance(),1/6)
    def test_tim_area(self):self.assertAlmostEqual(slab_resistance(area=200e-6)*2,slab_resistance())
    def test_tim_bad(self):
        with self.assertRaises(ValueError):slab_resistance(conductivity=-1)
    def test_expansion(self):self.assertAlmostEqual(mismatch()['displacement_m'],7.2e-6)
    def test_expansion_zero_match(self):self.assertEqual(mismatch(alpha_package=2.6e-6)['displacement_m'],0)
    def test_expansion_distance(self):self.assertAlmostEqual(mismatch(distance=10e-3)['nominal_shear_strain'],.144)
    def test_expansion_bad(self):
        with self.assertRaises(ValueError):mismatch(height=0)
    def test_steady_parallel(self):self.assertAlmostEqual(thermal_steady()['junction_rise_k'],24)
    def test_steady_heat_balance(self):
        x=thermal_steady();self.assertAlmostEqual(x['top_heat_w']+x['board_heat_w'],5);self.assertAlmostEqual(x['board_rise_k'],20)
    def test_steady_zero(self):self.assertEqual(thermal_steady(power=0)['junction_rise_k'],0)
    def test_steady_bad(self):
        with self.assertRaises(ValueError):thermal_steady(power=-1)
    def test_transient_initial(self):self.assertEqual(thermal_transient(duration=1)[0]['junction_rise_k'],0)
    def test_transient_energy(self):self.assertLess(max(abs(r['balance_j']) for r in thermal_transient(duration=300,dt=2)),1e-8)
    def test_transient_monotone_bounded(self):
        rows=thermal_transient();ys=[r['junction_rise_k'] for r in rows];self.assertTrue(all(a<=b<=24+1e-10 for a,b in zip(ys,ys[1:])));self.assertTrue(all(r['board_rise_k']<=r['junction_rise_k'] for r in rows))
    def test_transient_eventual_steady(self):self.assertAlmostEqual(thermal_transient(duration=5000,dt=5)[-1]['junction_rise_k'],24,places=7)
    def test_transient_partial_final_step(self):self.assertAlmostEqual(thermal_transient(duration=5,dt=2)[-1]['time_s'],5)
    def test_transient_zero_power(self):self.assertEqual(thermal_transient(power=0)[-1]['junction_rise_k'],0)
    def test_transient_grid_convergence(self):
        ref=thermal_transient(duration=30,dt=.125)[-1]['junction_rise_k'];errs=[abs(thermal_transient(duration=30,dt=h)[-1]['junction_rise_k']-ref) for h in [2,1,.5]];self.assertTrue(errs[0]>errs[1]>errs[2])
    def test_transient_bad(self):
        for k,v in [('dt',0),('duration',1e9),('c_j',-1),('r_top',math.inf)]:
            with self.assertRaises(ValueError):thermal_transient(**{k:v})
    def test_weibull_characteristic(self):self.assertAlmostEqual(weibull(1500)['survival'],math.exp(-1))
    def test_weibull_complement(self):
        x=weibull();self.assertAlmostEqual(x['cdf']+x['survival'],1)
    def test_weibull_exponential(self):self.assertAlmostEqual(weibull(100,beta=1,eta=200)['survival'],math.exp(-.5))
    def test_weibull_zero(self):self.assertEqual(weibull(0)['cdf'],0);self.assertEqual(weibull(0)['hazard_per_time'],0)
    def test_weibull_bad(self):
        with self.assertRaises(ValueError):weibull(-1)
    def test_km_manual_censor(self):
        rows=km([(1,1),(2,0),(3,1),(4,0)]);self.assertAlmostEqual(rows[0]['survival'],.75);self.assertAlmostEqual(rows[2]['survival'],.375)
    def test_km_tied_failure_censor(self):
        rows=km([(1,1),(1,0),(2,1)]);self.assertEqual(rows[0]['at_risk'],3);self.assertAlmostEqual(rows[0]['survival'],2/3);self.assertEqual(rows[1]['survival'],0)
    def test_km_all_censored(self):self.assertEqual(km([(1,0),(2,0)])[-1]['survival'],1)
    def test_km_order_invariant(self):self.assertEqual(km([(2,0),(1,1)]),km([(1,1),(2,0)]))
    def test_life_bad(self):
        for rows in [[],[(0,1)],[(1,2)],[(math.nan,1)],[(1,.5)]]:
            with self.assertRaises(ValueError):km(rows)
    def test_fit_score_zero(self):self.assertLess(abs(weibull_fit([(1,1),(2,1),(3,1),(4,0)])['score']),1e-12)
    def test_fit_scale_equivariance(self):
        data=[(1,1),(2,1),(3,1),(4,0)];a=weibull_fit(data);b=weibull_fit([(t*1000,e) for t,e in data]);self.assertAlmostEqual(a['beta'],b['beta']);self.assertAlmostEqual(a['eta']*1000,b['eta'])
    def test_fit_local_likelihood_maximum(self):
        data=[(1,1),(2,1),(3,1),(4,0)];f=weibull_fit(data);best=weibull_loglik(data,f['beta'],f['eta']);self.assertAlmostEqual(best,f['log_likelihood']);self.assertTrue(all(weibull_loglik(data,f['beta']*b,f['eta']*e)<best for b,e in [(.95,1),(1.05,1),(1,.95),(1,1.05)]))
    def test_fit_censor_contribution(self):
        a=weibull_fit([(1,1),(2,1),(3,1)]);b=weibull_fit([(1,1),(2,1),(3,1),(10,0)]);self.assertGreater(b['eta'],a['eta'])
    def test_fit_reject_unidentified(self):
        for data in [[(1,0),(2,0)],[(1,1),(2,0)],[(1,1),(1,1)]]:
            with self.assertRaises(ValueError):weibull_fit(data)
    def test_arrhenius_identity(self):self.assertEqual(arrhenius(use_k=300,stress_k=300),1)
    def test_arrhenius_direction(self):self.assertGreater(arrhenius(),1)
    def test_arrhenius_inverse(self):self.assertAlmostEqual(arrhenius(300,400)*arrhenius(400,300),1)
    def test_arrhenius_bad(self):
        with self.assertRaises(ValueError):arrhenius(use_k=0)
    def test_zero_fail_one(self):self.assertAlmostEqual(zero_fail(1,.95),.95)
    def test_zero_fail_exact_tail(self):self.assertAlmostEqual((1-zero_fail())**77,.05)
    def test_zero_fail_plan_minimal(self):
        n=required_zero_fail();self.assertLessEqual(zero_fail(n),.01);self.assertGreater(zero_fail(n-1),.01)
    def test_zero_fail_bad(self):
        for n in [0,-1,1.5,True]:
            with self.assertRaises(ValueError):zero_fail(n)
    def test_rate_upper(self):self.assertAlmostEqual(math.exp(-exponential_rate_upper()*77000),.05)
    def test_guardband_symmetry(self):self.assertAlmostEqual(guardband(.96),guardband(1.04))
    def test_guardband_tradeoff(self):self.assertGreater(guardband(.94,guard=0),guardband(.94,guard=.01));self.assertGreater(guardband(.96,guard=0),guardband(.96,guard=.01))
    def test_guardband_bad(self):
        with self.assertRaises(ValueError):guardband(guard=.05)
    def test_screen_error_denominators(self):
        x=classify([(1,1),(1,1.1),(.9,1),(.9,.9)]);self.assertEqual((x['good_pass'],x['bad_fail'],x['bad_pass'],x['good_fail']),(1,1,1,1));self.assertEqual(x['shipped_defect_fraction'],.5);self.assertEqual(x['bad_escape_fraction'],.5)
    def test_screen_empty_ship(self):self.assertIsNone(classify([(.9,.9)])['shipped_defect_fraction'])
    def test_yield(self):self.assertAlmostEqual(assembly_yield(.9,.8,3),.9**3*.8**2)
    def test_single_die(self):self.assertEqual(assembly_yield(.9,.8,1),.9)
    def test_yield_bad(self):
        with self.assertRaises(ValueError):assembly_yield(dies=0)
    def test_throughput(self):self.assertAlmostEqual(throughput(),9600)
    def test_throughput_not_superlinear(self):self.assertLess(throughput(sites=4,efficiency=.5),4*throughput(sites=1,efficiency=1))
    def test_throughput_bad(self):
        with self.assertRaises(ValueError):throughput(efficiency=2)


if __name__=='__main__':unittest.main()
