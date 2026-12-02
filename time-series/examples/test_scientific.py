"""Actual latest-stable library execution and leakage/selection invariants."""
import json,math,unittest
import numpy as np
from scientific_models import *
from forecastbench import rank_validation
from ts_core import acf,pacf,ar1_simulate,difference

class ScientificTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.y=[r['value'] for r in dataset(180,break_at=None)];cls.forecasts={m:fit_forecast(cls.y,6,m) for m in ['arima','sarima','dynamic','holtwinters','ridge','forest']};cls.mv=multivariate();cls.g=volatility()
    def test_pinned_versions(self):self.assertEqual(versions(),{'numpy':'2.5.5','scipy':'1.18.1','pandas':'3.1.2','statsmodels':'0.15.0','scikit-learn':'1.9.1','arch':'9.0.0'})
    def test_forecast_shapes_finite(self):
        for p in self.forecasts.values():self.assertEqual(len(p['mean']),6);self.assertTrue(np.isfinite(p['mean']).all());json.dumps(p,allow_nan=False)
    def test_state_space_intervals(self):
        for m in ['arima','sarima','dynamic']:
            p=self.forecasts[m];self.assertTrue(all(l<=v<=u for l,v,u in zip(p['lower'],p['mean'],p['upper'])));self.assertIn('conditional',p['interval_scope'])
    def test_point_only_not_false_intervals(self):
        for m in ['holtwinters','ridge','forest']:self.assertIsNone(self.forecasts[m]['lower']);self.assertEqual(self.forecasts[m]['interval_scope'],'point forecast only')
    def test_training_prefix_unchanged_by_later_data(self):
        a=dataset(180,break_at=None);b=dataset(240,break_at=216);self.assertEqual(a,b[:180])
    def test_stl_reconstruction(self):self.assertLess(decomposition(self.y)['max_reconstruction_error'],1e-10)
    def test_stationarity_nulls(self):
        p=stationarity(ar1_simulate(.3,400,101));self.assertLess(p['adf_pvalue'],.05);self.assertGreaterEqual(p['kpss_pvalue'],.05)
    def test_acf_parity(self):
        from statsmodels.tsa.stattools import acf as reference
        self.assertTrue(np.allclose(acf(self.y,8),reference(self.y,nlags=8,fft=False,adjusted=False)))
    def test_pacf_parity(self):
        from statsmodels.tsa.stattools import pacf_yw
        self.assertTrue(np.allclose(pacf(self.y,5),pacf_yw(self.y,nlags=5,method='mle')))
    def test_periodogram_numpy(self):
        from ts_core import periodogram
        x=np.asarray(self.y[:120]);expected=np.abs(np.fft.rfft(x-x.mean()))**2/len(x);self.assertTrue(np.allclose([r['power'] for r in periodogram(x)],expected))
    def test_var_stable(self):self.assertTrue(self.mv['var_stable']);self.assertEqual(np.asarray(self.mv['var_forecast']).shape,(5,2))
    def test_var_irf_identity(self):self.assertTrue(np.allclose(self.mv['reduced_form_irf'][0],np.eye(2)))
    def test_vecm_prediction(self):self.assertEqual(np.asarray(self.mv['vecm_forecast']).shape,(5,2));self.assertTrue(np.isfinite(self.mv['beta']).all())
    def test_garch_fitted_and_positive(self):self.assertEqual(self.g['convergence_flag'],0);self.assertTrue(all(v>0 for v in self.g['variance_forecast']));self.assertLess(self.g['params']['alpha[1]']+self.g['params']['beta[1]'],1)
    def test_zero_mean_variance_equals_residual_variance(self):self.assertTrue(np.allclose(self.g['variance_forecast'],self.g['residual_variance_forecast']))
    def test_selection_excludes_test(self):
        rows=[{'phase':'validation','method':'a','rmse':1},{'phase':'validation','method':'b','rmse':2},{'phase':'test','method':'a','rmse':100},{'phase':'test','method':'b','rmse':0}];self.assertEqual(rank_validation(rows)[0]['method'],'a');rows[-1]['rmse']=1000;self.assertEqual(rank_validation(rows)[0]['method'],'a')
    def test_selection_no_validation_rejects(self):
        with self.assertRaises(ValueError):rank_validation([{'phase':'test','method':'a','rmse':1}])
    def test_invalid_scientific_method(self):
        with self.assertRaises(ValueError):fit_forecast(self.y,1,'imaginary')

if __name__=='__main__':unittest.main()
