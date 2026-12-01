"""Conservation, analytic limits, identifiability and actual synthetic fit checks."""
import math,unittest
from fab_core import *


class ProcessModelsTests(unittest.TestCase):
    def test_mean_free_path_inverse_pressure(self):self.assertAlmostEqual(mean_free_path(1)/mean_free_path(10),10)
    def test_vacuum_domain(self):
        for v in [0,-1,math.inf,math.nan]:
            with self.assertRaises(ValueError):mean_free_path(v)
    def test_oxide_zero_time(self):self.assertEqual(oxidation(0,initial=50e-9),50e-9)
    def test_oxide_equation(self):
        for t in [.001,10,3600,1e6]:
            x=oxidation(t);a=1e-18/1e-11;self.assertAlmostEqual((x*x+a*x)/(1e-18*t),1,12)
    def test_oxide_monotonic(self):self.assertLess(oxidation(100),oxidation(200))
    def test_oxide_existing_layer(self):self.assertGreater(oxidation(3600,initial=20e-9),oxidation(3600))
    def test_oxide_composition(self):self.assertAlmostEqual(oxidation(1000,initial=oxidation(2000))/oxidation(3000),1,12)
    def test_oxide_domain(self):
        with self.assertRaises(ValueError):oxidation(-1)
    def test_lithography_scaling(self):
        a=lithography(13.5e-9,.33);b=lithography(13.5e-9,.55)
        self.assertAlmostEqual(a['resolution']/b['resolution'],.55/.33);self.assertAlmostEqual(a['depth_of_focus']/b['depth_of_focus'],(.55/.33)**2)
    def test_etch_zero_overrun(self):self.assertEqual(etch_budget(overetch=0)['underlayer_loss'],0)
    def test_etch_mask_exposed_all_time(self):self.assertAlmostEqual(etch_budget()['mask_loss']/1e-9,30)
    def test_etch_substrate_exposed_after_clear(self):self.assertAlmostEqual(etch_budget()['underlayer_loss']/1e-9,2)
    def test_etch_selectivity(self):self.assertAlmostEqual(etch_budget(selectivity=20)['underlayer_loss']/etch_budget(selectivity=10)['underlayer_loss'],.5)
    def test_etch_domain(self):
        with self.assertRaises(ValueError):etch_budget(overetch=-.1)
    def test_limited_diffusion_conserves_dose(self):
        budget=1e-15;limit=12*math.sqrt(budget);n=10000;dx=limit/n
        integral=(diffusion(0)+diffusion(limit))/2+sum(diffusion(i*dx) for i in range(1,n))
        self.assertAlmostEqual(integral*dx/1e17,1,10)
    def test_diffusion_broadens(self):self.assertAlmostEqual(diffusion(0,budget=4e-15)/diffusion(0,budget=1e-15),.5)
    def test_implant_conserves_dose_near_surface(self):
        for rp in [0,10e-9,60e-9]:
            limit=300e-9;n=10000;dx=limit/n
            total=(implant(0,rp=rp)+implant(limit,rp=rp))/2+sum(implant(i*dx,rp=rp) for i in range(1,n))
            self.assertAlmostEqual(total*dx/1e17,1,6)
    def test_implant_peak(self):self.assertGreater(implant(60e-9),implant(40e-9))
    def test_budget_additivity(self):self.assertAlmostEqual(thermal_budget([(10,1e-16),(100,1e-18)]),1.1e-15,27)
    def test_budget_domain(self):
        with self.assertRaises(ValueError):thermal_budget([(-1,1e-15)])
    def test_ald_delay(self):self.assertAlmostEqual(ald(100,nucleation_delay=10)/1e-9,9)
    def test_ald_integer_domain(self):
        for v in [1.5,-1,True]:
            with self.assertRaises(ValueError):ald(v)
    def test_sheet_scaling(self):self.assertAlmostEqual(sheet_resistance(thickness=20e-9)/sheet_resistance(thickness=40e-9),2)
    def test_capability_centered(self):
        r=capability([-1,0,1],-3,3);self.assertAlmostEqual(r['cp'],r['cpk']);self.assertEqual(r['sample_sd'],1)
    def test_capability_negative_outside(self):self.assertLess(capability([4,5,6],-1,1)['cpk'],0)
    def test_capability_zero_spread(self):
        with self.assertRaises(ValueError):capability([1,1],0,2)
    def test_yield_zero_defects(self):self.assertEqual(yield_models(0)['poisson'],1)
    def test_clustering_limit(self):
        r=yield_models(clustering=1e8);self.assertAlmostEqual(r['poisson'],r['negative_binomial'],8)
    def test_yield_models_order(self):
        r=yield_models(1e5,1e-5);self.assertGreater(r['negative_binomial'],r['poisson'])
    def test_yield_area(self):self.assertLess(yield_models(die_area=2e-5)['poisson'],yield_models(die_area=1e-5)['poisson'])


class SyntheticDOETests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows=synthetic_design();cls.x=[coded_features(r['dose_coded'],r['focus_coded']) for r in cls.rows]
        cls.cd=qr_fit(cls.x,[r['cd_nm'] for r in cls.rows]);cls.pr=qr_fit(cls.x,[r['resist_nm'] for r in cls.rows])
    def test_design_size(self):self.assertEqual(len(self.rows),18);self.assertEqual(len({(r['dose_coded'],r['focus_coded']) for r in self.rows}),9)
    def test_true_cd_coefficients(self):
        for a,b in zip(self.cd['coefficients'],[40,-2,0,.8,.6,4]):self.assertAlmostEqual(a,b,11)
    def test_true_resist_coefficients(self):
        for a,b in zip(self.pr['coefficients'],[90,-8,0,1.5,0,-10]):self.assertAlmostEqual(a,b,11)
    def test_nonzero_replicate_residual(self):self.assertGreater(self.cd['sse'],.1);self.assertEqual(self.cd['degrees_of_freedom'],12)
    def test_residual_orthogonality(self):
        for i in range(6):self.assertLess(abs(sum(row[i]*err for row,err in zip(self.x,self.cd['residuals']))),1e-11)
    def test_holdout_exact_known_synthetic_law(self):
        for d,f in [(-.7,.2),(.2,.8),(.45,-.6)]:self.assertAlmostEqual(predict(self.cd['coefficients'],d,f),synthetic_truth(d,f)[0],11)
    def test_linear_omission_detected(self):
        fit=qr_fit([r[:3] for r in self.x],[r['cd_nm'] for r in self.rows]);self.assertGreater(fit['sse'],self.cd['sse']+10)
    def test_rank_deficiency_rejected(self):
        with self.assertRaises(ValueError):qr_fit([[1,1],[1,1],[1,1]],[1,2,3])
    def test_finite_design_required(self):
        with self.assertRaises(ValueError):qr_fit([[1,0],[1,math.nan]],[1,2])
        with self.assertRaises(ValueError):qr_fit([[]],[1])
    def test_coded_range(self):
        with self.assertRaises(ValueError):coded_features(1.1,0)
    def test_window_grid_size(self):self.assertEqual(len(process_window(self.cd['coefficients'],self.pr['coefficients'])),1681)
    def test_window_pass_rule(self):
        for r in process_window(self.cd['coefficients'],self.pr['coefficients'],11):self.assertEqual(bool(r['passes']),38-1e-9<=r['cd_nm']<=42+1e-9 and r['resist_nm']>=75-1e-9)
    def test_window_matches_independent_known_coefficients(self):
        a=process_window(self.cd['coefficients'],self.pr['coefficients']);b=process_window([40,-2,0,.8,.6,4],[90,-8,0,1.5,0,-10])
        self.assertEqual([r['passes'] for r in a],[r['passes'] for r in b])
    def test_exact_boundary_included(self):
        self.assertEqual(process_window([42,0,0],[75,0,0],3)[0]['passes'],1)
    def test_window_contains_pass_and_fail(self):
        r=process_window(self.cd['coefficients'],self.pr['coefficients']);self.assertTrue(any(p['passes'] for p in r));self.assertTrue(any(not p['passes'] for p in r))
    def test_grid_domain(self):
        with self.assertRaises(ValueError):process_window(self.cd['coefficients'],self.pr['coefficients'],2)


if __name__=='__main__':unittest.main()
