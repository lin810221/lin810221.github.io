"""Independent analytic identities, indices, state and transform normalizations."""
import cmath,math,unittest
from signal_core import *


class SignalsTests(unittest.TestCase):
    def assertSequenceNear(self,a,b,tol=1e-11):
        self.assertEqual(len(a),len(b));self.assertTrue(all(abs(x-y)<=tol*max(1,abs(y)) for x,y in zip(a,b)),(a,b))
    def test_sinc_at_zero(self):self.assertEqual(sinc(0),1)
    def test_sinc_zeros(self):self.assertTrue(all(abs(sinc(n))<1e-14 for n in [-3,-1,1,4]))
    def test_energy(self):self.assertEqual(energy([1,2j,-1]),6)
    def test_rms(self):self.assertAlmostEqual(rms([1,-1,1,-1]),1)
    def test_sequence_bad(self):
        for x in [[],[math.nan],[complex(1,math.inf)]]:
            with self.assertRaises(ValueError):energy(x)
    def test_convolution_manual(self):self.assertSequenceNear(convolve([1,2,1],[1,-1]),[1,1,-1,-1])
    def test_convolution_identity(self):self.assertSequenceNear(convolve([1,2j,3],[1]),[1,2j,3])
    def test_convolution_commutes(self):self.assertSequenceNear(convolve([1,2,3],[4,-1]),convolve([4,-1],[1,2,3]))
    def test_convolution_associates(self):self.assertSequenceNear(convolve(convolve([1,2],[1,-1]),[2,3]),convolve([1,2],convolve([1,-1],[2,3])))
    def test_convolution_origin(self):self.assertEqual(indexed_convolve([1],[1],-3,2)['start'],-1)
    def test_convolution_origin_bad(self):
        with self.assertRaises(ValueError):indexed_convolve([1],[1],.5,0)
    def test_correlation_lag(self):
        a=correlate([0,0,1,2,0],[1,2]);peak=max(range(len(a['values'])),key=lambda k:a['values'][k].real);self.assertEqual(a['start']+peak,2)
    def test_correlation_conjugate(self):self.assertSequenceNear(correlate([1j],[1j])['values'],[1])
    def test_circular_manual(self):self.assertSequenceNear(circular_convolve([1,2,3],[1,1],3),[4,3,5])
    def test_circular_padded_linear(self):self.assertSequenceNear(circular_convolve([1,2,3],[1,1],4),convolve([1,2,3],[1,1]))
    def test_circular_no_silent_crop(self):
        with self.assertRaises(ValueError):circular_convolve([1,2,3],[1],2)
    def test_dft_impulse(self):self.assertSequenceNear(dft([1,0,0,0]),[1]*4)
    def test_dft_dc(self):self.assertSequenceNear(dft([2]*4),[8,0,0,0])
    def test_dft_tone_bin(self):self.assertSequenceNear(dft([cmath.exp(2j*math.pi*n/8) for n in range(8)]),[0,8,0,0,0,0,0,0])
    def test_dft_inverse(self):
        x=[1,2j,3-1j,-2];self.assertSequenceNear(dft(dft(x),True),x)
    def test_dft_parseval(self):
        x=[1,2j,3-1j,-2];self.assertAlmostEqual(energy(x),energy(dft(x))/len(x))
    def test_fft_equals_independent_dft(self):
        for n in [1,2,8,32]:
            x=[complex(math.sin(i*.7),math.cos(i*.4)) for i in range(n)];self.assertSequenceNear(fft(x),dft(x))
    def test_fft_inverse(self):
        x=[1,2j,3,-4,1,2,0,1];self.assertSequenceNear(fft(fft(x),True),x)
    def test_fft_bad_length(self):
        with self.assertRaises(ValueError):fft([1,2,3])
    def test_convolution_theorem(self):
        x=[1,2,3,0,0,0,0,0];h=[1,-1,0,0,0,0,0,0];self.assertSequenceNear(fft([a*b for a,b in zip(fft(x),fft(h))],True),circular_convolve(x,h,8))
    def test_real_conjugate_symmetry(self):
        z=fft([1,2,3,4,5,6,7,8]);self.assertTrue(all(abs(z[-k]-z[k].conjugate())<1e-11 for k in range(1,8)))
    def test_amplitude_dc(self):self.assertAlmostEqual(amplitude_spectrum(dft([3]*8))[0],3)
    def test_amplitude_nyquist(self):self.assertAlmostEqual(amplitude_spectrum(dft([(-1)**n for n in range(8)]))[-1],1)
    def test_amplitude_cosine(self):self.assertAlmostEqual(amplitude_spectrum(dft([.7*math.cos(2*math.pi*n/8) for n in range(8)]))[1],.7)
    def test_amplitude_odd_last_bin(self):self.assertAlmostEqual(amplitude_spectrum(dft([.7*math.cos(4*math.pi*n/5) for n in range(5)]))[-1],.7)
    def test_filter_fir_prefix(self):
        x=[1,2,3,4];b=[.5,.5];self.assertSequenceNear(filter_df(b,[1],x),convolve(x,b)[:len(x)])
    def test_filter_impulse_geometric(self):self.assertSequenceNear(filter_df([1],[1,-.5],[1]+[0]*5),[.5**n for n in range(6)])
    def test_filter_initial_state(self):self.assertSequenceNear(filter_df([1],[1,-.5],[0,0],past_y=[2]),[1,.5])
    def test_filter_input_history(self):self.assertSequenceNear(filter_df([1,1],[1],[1,2],past_x=[5]),[6,3])
    def test_filter_leading_normalization(self):self.assertSequenceNear(filter_df([2],[2,-1],[1,0,0]),[1,.5,.25])
    def test_filter_bad(self):
        for a,px,py in [([0],None,None),([1,-.5],None,[]),([1],[],[1])]:
            with self.assertRaises(ValueError):filter_df([1],a,[1],past_x=px,past_y=py)
    def test_response_dc(self):self.assertAlmostEqual(abs(frequency_response([.2],[1,-.8],0)),1)
    def test_response_nyquist(self):self.assertAlmostEqual(abs(frequency_response([.2],[1,-.8],math.pi)),1/9)
    def test_response_pole_rejected(self):
        with self.assertRaises(ValueError):frequency_response([1],[1,-1],0)
    def test_fir_symmetry(self):
        h=lowpass_fir();self.assertSequenceNear(h,h[::-1]);self.assertAlmostEqual(sum(h),1)
    def test_fir_frequency_selectivity(self):
        h=lowpass_fir();self.assertGreater(abs(frequency_response(h,[1],.1)),.9);self.assertLess(abs(frequency_response(h,[1],2.5)),.01)
    def test_fir_bad(self):
        for n,f in [(2,.1),(4,.1),(65,0),(65,.5)]:
            with self.assertRaises(ValueError):lowpass_fir(n,f)
    def test_periodic_hann(self):
        h=periodic_hann(16);self.assertEqual(h[0],0);self.assertAlmostEqual(sum(h)/16,.5)
    def test_alias_cosine_equality(self):
        f=alias_frequency(700,1000);self.assertEqual(f,-300);self.assertTrue(all(abs(math.cos(2*math.pi*700*n/1000)-math.cos(2*math.pi*f*n/1000))<1e-11 for n in range(100)))
    def test_alias_nyquist_endpoint(self):self.assertEqual(alias_frequency(500,1000),-500)
    def test_alias_bad(self):
        with self.assertRaises(ValueError):alias_frequency(1,0)
    def test_nyquist_sine_counterexample(self):self.assertTrue(all(abs(math.sin(math.pi*n))<1e-13 for n in range(30)))
    def test_sinc_sample_interpolation(self):
        x=[1,2,-1,3];self.assertSequenceNear(reconstruct_sinc(x,[0,.1,.2,.3],10),x)
    def test_sinc_origin(self):self.assertSequenceNear(reconstruct_sinc([1,2],[-.1,0],10,-1),[1,2])
    def test_sinc_bad_origin(self):
        with self.assertRaises(ValueError):reconstruct_sinc([1],[0],1,.5)
    def test_ct_convolution_known(self):self.assertAlmostEqual(ct_exp_convolution(1),math.exp(-1)-math.exp(-2))
    def test_ct_convolution_equal_rates(self):self.assertAlmostEqual(ct_exp_convolution(2,3,3),2*math.exp(-6))
    def test_ct_convolution_near_rates(self):self.assertAlmostEqual(ct_exp_convolution(2,3,3+1e-10),2*math.exp(-6),places=10)
    def test_ct_convolution_support(self):self.assertEqual(ct_exp_convolution(-1),0);self.assertEqual(ct_exp_trapezoid(0),0)
    def test_ct_trapezoid_convergence(self):
        exact=ct_exp_convolution(2);errs=[abs(ct_exp_trapezoid(2,panels=n)-exact) for n in [10,20,40]];self.assertTrue(errs[0]>errs[1]>errs[2]);self.assertGreater(errs[0]/errs[1],3.9)
    def test_rectangle_triangle(self):self.assertEqual(rectangle_convolution(1),1);self.assertEqual(rectangle_convolution(.5),.5);self.assertEqual(rectangle_convolution(2),0)
    def test_rectangle_plateau(self):self.assertEqual(rectangle_convolution(1.5,1,2),1)
    def test_ct_bad(self):
        with self.assertRaises(ValueError):ct_exp_convolution(1,a=0)
        with self.assertRaises(ValueError):ct_exp_trapezoid(1,panels=0)
    def test_rc_zoh_step(self):
        y=rc_zoh([1]*20,tau=2,dt=.1);self.assertSequenceNear(y,[1-math.exp(-n*.1/2) for n in range(21)])
    def test_rc_zoh_nonzero_initial(self):self.assertSequenceNear(rc_zoh([0]*5,initial=2),[2*math.exp(-n*.1) for n in range(6)])
    def test_rc_zoh_state_origin(self):self.assertEqual(len(rc_zoh([1]*4)),5);self.assertEqual(rc_zoh([1])[0],0)
    def test_laplace_same_expression_different_support(self):self.assertEqual(laplace_exponential(1),.5);self.assertEqual(laplace_exponential(-2,side='left'),-1)
    def test_laplace_roc_reject(self):
        for s,side in [(-1,'right'),(0,'left')]:
            with self.assertRaises(ValueError):laplace_exponential(s,side=side)
    def test_z_geometric_series(self):
        z=1.2+.4j;self.assertAlmostEqual(abs(z_geometric(z)-sum(.5**n*z**(-n) for n in range(100))),0)
    def test_z_left_series(self):
        z=.2+.1j;self.assertAlmostEqual(abs(z_geometric(z,side='left')-sum(-.5**n*z**(-n) for n in range(-1,-101,-1))),0)
    def test_z_roc_reject(self):
        for z,side in [(.5,'right'),(1,'left'),(0,'left')]:
            with self.assertRaises(ValueError):z_geometric(z,side=side)


if __name__=='__main__':unittest.main()
