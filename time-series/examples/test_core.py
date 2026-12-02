"""Analytic answers, information boundaries, domain limits and temporal invariants."""
import math,unittest
from ts_core import *

class CoreTests(unittest.TestCase):
    def test_difference_linear(self):self.assertEqual(difference([2,5,8,11]),[3,3,3])
    def test_difference_quadratic(self):self.assertEqual(difference([0,1,4,9,16],order=2),[2,2,2])
    def test_seasonal_difference(self):self.assertEqual(difference([1,2,3,4,2,3,4,5],4),[1]*4)
    def test_invert_seasonal(self):self.assertEqual(invert_difference([1,2,3],[1,1,1,1],3),[2,3,4,3])
    def test_invalid_difference(self):
        for args in [([1],1,1),([1,2],0,1),([1,2],1,4)]:
            with self.assertRaises(ValueError):difference(*args)
    def test_moving_past(self):self.assertEqual(moving_average([1,2,3,100],3),[None,None,2,35])
    def test_mean_finite(self):
        with self.assertRaises(ValueError):mean([float('nan')])
    def test_acf_alternating(self):self.assertEqual(acf([1,-1,1,-1],2),[1,-.75,.5])
    def test_acf_shift_invariant(self):self.assertEqual(acf([1,3,2,4],2),acf([11,13,12,14],2))
    def test_acf_constant(self):
        with self.assertRaises(ValueError):acf([2,2,2])
    def test_pacf_first(self):self.assertAlmostEqual(pacf([1,2,0,3,1,4],2)[1],acf([1,2,0,3,1,4],1)[1])
    def test_pacf_second(self):
        x=[1,2,0,3,1,4];r=acf(x,2);self.assertAlmostEqual(pacf(x,2)[2],(r[2]-r[1]**2)/(1-r[1]**2))
    def test_ljung_known(self):self.assertAlmostEqual(ljung_box([1,-1,1,-1],1),4.5)
    def test_naive(self):self.assertEqual(baseline([1,2,4],3),[4]*3)
    def test_mean_baseline(self):self.assertEqual(baseline([1,2,6],2,'mean'),[3,3])
    def test_drift(self):self.assertEqual(baseline([1,3,5],3,'drift'),[7,9,11])
    def test_seasonal_wrap(self):self.assertEqual(baseline([1,2,3,4],5,'seasonal',2),[3,4,3,4,3])
    def test_invalid_baseline(self):
        for args in [([1],2,'drift'),([1,2],2,'seasonal',3),([1,2],0,'naive')]:
            with self.assertRaises(ValueError):baseline(*args)
    def test_metrics(self):
        r=accuracy([1,4],[2,2],[1,2,3]);self.assertEqual(r['mae'],1.5);self.assertAlmostEqual(r['rmse'],math.sqrt(2.5));self.assertEqual(r['bias'],.5);self.assertEqual(r['mase'],1.5)
    def test_scale_constant_undefined(self):self.assertIsNone(accuracy([1],[2],[3,3])['mase'])
    def test_mase_train_only(self):self.assertEqual(accuracy([100],[101],[1,2,3])['mase'],1)
    def test_pinball_asymmetric(self):self.assertAlmostEqual(pinball([0,3],[1,1],.8),.9)
    def test_interval_penalty(self):self.assertEqual(interval_score([5],[0],[3],.2),{'score':23,'coverage':0,'width':3})
    def test_interval_boundary(self):self.assertEqual(interval_score([0,3],[0,0],[3,3],.1)['coverage'],1)
    def test_crossed_intervals_reject(self):
        with self.assertRaises(ValueError):interval_score([0],[2],[1])
    def test_origins_no_future(self):
        for s in origins(30,10,3,4,2):self.assertLess(s['end']-1,s['test_start']);self.assertEqual(s['test_start']-s['end'],2);self.assertLessEqual(s['test_end'],30)
    def test_rolling_window(self):self.assertTrue(all(r['end']-r['start']==8 for r in origins(30,10,3,4,0,8)))
    def test_no_complete_origin(self):
        with self.assertRaises(ValueError):origins(10,8,4)
    def test_ses_known(self):self.assertEqual(ses([10,14,12],.5)['levels'],[10,12,12])
    def test_ses_forecast_precedes_update(self):self.assertEqual(ses([10,14,12],.5)['fitted'],[10,10,12])
    def test_ses_extremes(self):self.assertEqual(ses([10,14,12],0)['forecast'],10);self.assertEqual(ses([10,14,12],1)['forecast'],12)
    def test_holt_linear(self):
        for actual,expected in zip(holt([1,2,3,4],.3,.1,1,3)['forecast'],[5,6,7]):self.assertAlmostEqual(actual,expected)
    def test_holt_damping(self):self.assertLess(holt([1,2,3,4],.3,.1,.8,20)['forecast'][-1],holt([1,2,3,4],.3,.1,1,20)['forecast'][-1])
    def test_ar1_mean_variance(self):
        r=ar1_forecast(4,0,.5,2,3);self.assertEqual(r['mean'],[2,1,.5]);self.assertEqual(r['variance'],[4,5,5.25])
    def test_ar1_stationary_limit(self):self.assertAlmostEqual(ar1_forecast(4,2,.8,1,500)['variance'][-1],1/(1-.8**2))
    def test_ar1_reject_unit_root(self):
        with self.assertRaises(ValueError):ar1_forecast(1,0,1,1)
    def test_simulation_seed(self):self.assertEqual(ar1_simulate(n=20),ar1_simulate(n=20))
    def test_simulation_known_zero(self):self.assertEqual(ar1_simulate(.5,5,1,3,0),[3]*5)
    def test_kalman_known(self):
        r=kalman_local([2],0,1,0,1)[0];self.assertEqual(r['gain'],.5);self.assertEqual(r['filtered'],1);self.assertEqual(r['filtered_variance'],.5)
    def test_kalman_missing(self):
        r=kalman_local([1,None,None],.2,1,0,1);self.assertIsNone(r[1]['innovation']);self.assertEqual(r[1]['gain'],0);self.assertEqual(r[1]['filtered'],r[0]['filtered']);self.assertGreater(r[2]['filtered_variance'],r[1]['filtered_variance'])
    def test_kalman_high_noise(self):self.assertLess(kalman_local([2],0,100,0,1)[0]['gain'],kalman_local([2],0,1,0,1)[0]['gain'])
    def test_periodogram_peak(self):
        r=periodogram([math.sin(2*math.pi*t/12) for t in range(120)]);self.assertAlmostEqual(max(r,key=lambda v:v['power'])['frequency'],1/12)
    def test_periodogram_parseval(self):
        x=[math.sin(2*math.pi*t/8) for t in range(32)];p=periodogram(x);self.assertAlmostEqual((p[0]['power']+p[-1]['power']+2*sum(r['power'] for r in p[1:-1]))/32,.5)
    def test_garch_index(self):self.assertEqual(garch_variance([3],.1,.1,.8,1)['variance'],[1]);self.assertAlmostEqual(garch_variance([3],.1,.1,.8,1)['next'],1.8)
    def test_garch_limit(self):self.assertAlmostEqual(garch_forecast(4,.1,.1,.8,500)[-1],1)
    def test_garch_nonstationary(self):
        with self.assertRaises(ValueError):garch_variance([1],.1,.2,.9)
    def test_features_origin_label(self):
        r=lag_rows(range(10),[1,3],2,3)[0];self.assertEqual(r,{'origin':2,'target':4,'features':[2,0,1],'label':4})
    def test_future_label_not_feature(self):
        a=lag_rows(range(20),[1,3],2,3);b=lag_rows(list(range(10))+[1000]*10,[1,3],2,3);self.assertEqual(a[7]['features'],b[7]['features']);self.assertNotEqual(a[7]['label'],b[7]['label'])
    def test_block_contiguity(self):
        r=block_resample(list(range(12)),3,19);self.assertEqual(len(r),12)
        for i in range(0,12,3):self.assertEqual(r[i+1],(r[i]+1)%12);self.assertEqual(r[i+2],(r[i]+2)%12)
    def test_conformal_corrected_rank(self):self.assertEqual(conformal_radius(list(range(1,10)),.2),8)
    def test_conformal_insufficient(self):self.assertIsNone(conformal_radius([1,2,3],.1))
    def test_reconcile_known(self):self.assertEqual(reconcile([100,60,50],[4,1,1]),[106.66666666666667,58.333333333333336,48.333333333333336])
    def test_reconcile_coherent_identity(self):self.assertEqual(reconcile([100,60,40]),[100,60,40])
    def test_reconcile_constraint(self):
        a,b,c=reconcile([8,7,5],[2,3,4]);self.assertAlmostEqual(a,b+c)
    def test_croston_constant(self):self.assertEqual(croston([2,2,2],.2)['croston'],2)
    def test_croston_zeros(self):self.assertEqual(croston([0,0,0])['croston'],0)
    def test_croston_gaps(self):self.assertAlmostEqual(croston([0,2,0,2],.2)['croston'],1)
    def test_sba(self):self.assertAlmostEqual(croston([2,2],.2)['sba'],1.8)
    def test_cusum_boundary(self):self.assertEqual([r['alarm'] for r in cusum([2]*4,0,.5,5)],[False,False,False,True])
    def test_cusum_centered(self):self.assertFalse(any(r['alarm'] for r in cusum([.1,-.1]*10)))
    def test_lognormal(self):self.assertEqual(lognormal_mean(0,0),{'median':1,'mean':1});self.assertAlmostEqual(lognormal_mean(0,2)['mean'],math.e)
    def test_vintage_release(self):
        x=[{'event':0,'release':1,'value':10},{'event':0,'release':4,'value':12}];self.assertEqual(availability(x,2)[0]['value'],10);self.assertEqual(availability(x,5)[0]['value'],12);self.assertEqual(availability(x,0),{})
    def test_duplicate_vintage(self):
        with self.assertRaises(ValueError):availability([{'event':0,'release':1,'value':10}]*2,2)
    def test_bounds(self):
        for fn,args in [(vector,[[]]),(vector,[[1]*20001]),(ses,[[1],2]),(holt,[[1,2],.3,.1,0]),(pinball,[[1],[2],1]),(conformal_radius,[[-1],.2]),(reconcile,[[1,2,3],[1,0,1]]),(periodogram,[[1]*513])]:
            with self.assertRaises(ValueError):fn(*args)

if __name__=='__main__':unittest.main()
