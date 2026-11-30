"""Conservation, derivatives, domain and portable reporting tests; no simulator required."""
import cmath,csv,hashlib,json,math,shutil,unittest,uuid
from pathlib import Path
from analog_core import *
from run_lab import run_lab
from project import hand_analysis,export,netlist


class AnalogTests(unittest.TestCase):
    def close(self,a,b,tolerance=1e-9):self.assertLessEqual(abs(a-b),tolerance*max(1,abs(b)))
    def test_finite_domain(self):
        for x in [True,float('nan'),float('inf'),1j]:
            with self.subTest(x=x),self.assertRaises(ValueError):real(x)
    def test_thermal_voltage(self):self.close(thermal_voltage(),.025851999786435535)
    def test_temperature_domain(self):
        for t in [0,-1,float('nan')]:
            with self.assertRaises(ValueError):thermal_voltage(t)
    def test_root_solution(self):self.close(bisect(lambda x:x*x-2,0,2),math.sqrt(2))
    def test_root_bracket(self):
        with self.assertRaises(ValueError):bisect(lambda x:x*x+1,0,2)
    def test_diode_zero(self):self.assertEqual(diode_bias(0)['current_a'],0)
    def test_diode_kvl_and_shockley(self):
        d=diode_bias();self.close(d['kvl_residual_v'],0);self.close(diode_current(d['voltage_v']),d['current_a'])
    def test_diode_derivative(self):
        d=diode_bias();h=1e-7;g=(diode_current(d['voltage_v']+h)-diode_current(d['voltage_v']-h))/(2*h);self.close(1/g,d['dynamic_ohm'],1e-7)
    def test_diode_reverse_saturation(self):self.close(diode_current(-1),-1e-12,1e-16)
    def test_exponential_overflow_rejected(self):
        with self.assertRaises(ValueError):diode_current(100)
    def test_diode_load_line_monotonic(self):
        a,b=diode_bias(1),diode_bias(5);self.assertLess(a['voltage_v'],b['voltage_v']);self.assertLess(a['current_a'],b['current_a'])
    def test_diode_positive_parameters(self):
        for kwargs in [{'resistance':0},{'isat':-1},{'ideality':0}]:
            with self.assertRaises(ValueError):diode_bias(**kwargs)
    def test_bjt_kcl_and_bias(self):
        d=bjt_bias();self.close(d['ie_a'],d['ic_a']+d['ib_a']);self.close((9-d['vb_v'])/68000,d['vb_v']/15000+d['ib_a'])
        self.close(d['ic_a'],diode_current(d['vbe_v'],1e-15));self.assertTrue(0<d['ve_v']<d['vb_v']<d['vc_v']<9)
    def test_bjt_beta_relation(self):
        for beta in [50,100,300]:
            d=bjt_bias(beta=beta);self.close(d['ic_a']/d['ib_a'],beta)
    def test_bjt_active_region_guard(self):
        with self.assertRaises(ValueError):bjt_bias(rc=100000)
    def test_ce_no_degen_limit(self):self.close(ce_gain(.04,100,2500)['base_gain'],-100)
    def test_ce_strong_degen_limit(self):
        g=ce_gain(40,10000,3300,1000)['base_gain'];self.close(g,-3.3,.001)
    def test_ce_load_and_source_reduce_gain(self):
        a=ce_gain(.04,100,3300,100);b=ce_gain(.04,100,2000,100,1000,10000)
        self.assertLess(abs(b['source_gain']),abs(a['base_gain']))
    def test_ce_complex_bypass(self):self.assertNotEqual(run_lab(9)['source_gain']['imag'],0)
    def test_parallel(self):self.close(parallel(1000,2000),2000/3)
    def test_parallel_domain(self):
        for values in [(),(0,),(-1,2)]:
            with self.assertRaises(ValueError):parallel(*values)
    def test_mos_cutoff(self):self.assertEqual(mos_current(1,2)['id_a'],0)
    def test_mos_region_boundaries_continuous(self):
        a=mos_current(1.5,.5-1e-8);b=mos_current(1.5,.5+1e-8);self.close(a['id_a'],b['id_a']);self.assertEqual(a['region'],'triode');self.assertEqual(b['region'],'saturation')
    def test_mos_known_dc(self):self.close(mos_current(1.5,3)['id_a'],.0025);self.close(mos_current(1.5,.1)['id_a'],.0009)
    def test_mos_gm_finite_difference(self):
        for vds in [.1,3]:
            h=1e-6;expected=(mos_current(1.5+h,vds)['id_a']-mos_current(1.5-h,vds)['id_a'])/(2*h);self.close(mos_current(1.5,vds)['gm_s'],expected)
    def test_mos_gds_finite_difference(self):
        for vds in [.1,3]:
            h=1e-6;expected=(mos_current(1.5,vds+h,channel_lambda=.02)['id_a']-mos_current(1.5,vds-h,channel_lambda=.02)['id_a'])/(2*h);self.close(mos_current(1.5,vds,channel_lambda=.02)['gds_s'],expected)
    def test_mos_negative_vds_guard(self):
        with self.assertRaises(ValueError):mos_current(2,-1)
    def test_mos_follower_kcl(self):
        d=mos_follower();self.close(d['source_v']/1000,mos_current(2-d['source_v'],9-d['source_v'])['id_a']);self.assertTrue(0<d['gain']<1)
    def test_diff_pair_tail_conservation(self):
        for v in [-1,-.02,0,.02,1]:
            d=diff_pair(v);self.close(d['ic1_a']+d['ic2_a'],.002*100/101)
    def test_diff_pair_symmetry(self):self.close(diff_pair(.02)['ic1_a'],diff_pair(-.02)['ic2_a'])
    def test_diff_pair_slope(self):
        h=1e-8;g=(diff_pair(h)['difference_a']-diff_pair(-h)['difference_a'])/(2*h);self.close(g,(.002*100/101)/(2*thermal_voltage()))
    def test_mirror_base_current(self):self.close(mirror(.001),.001/1.02)
    def test_mirror_large_beta_limit(self):self.close(mirror(.001,beta=1e10),.001)
    def test_closed_opamp_dc(self):self.close(opamp_closed(0),100000/(1+10000))
    def test_closed_opamp_pole(self):
        dc=abs(opamp_closed(0));fc=10*(1+100000/10);self.close(abs(opamp_closed(fc)),dc/math.sqrt(2))
    def test_sallen_key_cutoff(self):
        k=3-math.sqrt(2);fc=1/(2*math.pi*1e-4);self.close(abs(sallen_key(fc)),k/math.sqrt(2));self.close(sallen_key(0),k)
    def test_sallen_key_stability_guard(self):
        with self.assertRaises(ValueError):sallen_key(1000,gain=3)
    def test_noise_power_addition(self):
        d=noise(1000,20000,voltage_density=5e-9,current_density=1e-12);self.close(d['rms_v']**2,(4*KB*300*1000+25e-18+1e-18)*20000,1e-20)
    def test_noise_bandwidth_sqrt(self):self.close(noise(1000,400)['rms_v'],2*noise(1000,100)['rms_v'],1e-15)
    def test_phase_margin_trend(self):self.assertLess(loop_metrics(pole2=10000)['phase_margin_deg'],loop_metrics(pole2=1000000)['phase_margin_deg'])
    def test_phase_margin_unity_loop(self):
        with self.assertRaises(ValueError):loop_metrics(a0=1,feedback=.1)
    def test_coherent_thd(self):
        d=run_lab(22);self.close(d['dc'],2);self.close(d['peak_amplitudes'][0],1);self.close(d['thd'],.1)
    def test_thd_missing_fundamental(self):
        with self.assertRaises(ValueError):harmonics([1]*1024)
    def test_interpolation(self):self.assertEqual(interpolate([[0,0],[1,2],[2,0]],[.5,1,1.5]),[1,2,1])
    def test_interpolation_domain(self):
        for rows,times in [([[0,0],[1,1]],[-1]),([[0,0],[0,1]],[0]),([[0,0],[1,1]],[.8,.2])]:
            with self.assertRaises(ValueError):interpolate(rows,times)
    def test_all_optional_labs_finite_json(self):
        for n in range(1,25):self.assertTrue(json.dumps(run_lab(n),allow_nan=False))
    def test_project_hand_is_marked_approximate(self):self.assertIn('NOT a simulation',hand_analysis()['scope'])
    def test_project_only_reviewed_amplitudes(self):
        self.assertIn('.param AMP=0.005',netlist(.005))
        with self.assertRaises(ValueError):netlist(1)
    def test_project_export_no_overwrite_and_manifest(self):
        runtime=Path(__file__).resolve().parent/'.runtime';runtime.mkdir(exist_ok=True);target=runtime/uuid.uuid4().hex
        try:
            d=export(target);self.assertIn('not run',d['simulation'])
            with self.assertRaises(FileExistsError):export(target)
            for name,digest in json.loads((target/'manifest.json').read_text()).items():self.assertEqual(hashlib.sha256((target/name).read_bytes()).hexdigest(),digest)
        finally:
            assert target.resolve().is_relative_to(runtime.resolve());shutil.rmtree(target)


if __name__=='__main__':unittest.main(verbosity=2)
