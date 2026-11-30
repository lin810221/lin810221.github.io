"""Independent numerical, conservation, boundary and portable-export checks."""
import cmath
import csv
import hashlib
import json
import math
from pathlib import Path
import random
import shutil
import unittest
import uuid
from circuit_core import *
from project import analyze, export
from run_lab import run_lab
from spice_compare import dc_circuit


class CircuitTests(unittest.TestCase):
    def assertClose(self, a, b, tolerance=1e-10):
        self.assertLessEqual(abs(a-b), tolerance*max(1, abs(b)))

    def test_linear_known_solution(self):
        self.assertEqual(solve_linear([[2,1],[1,-1]],[5,1]), [2+0j,1+0j])

    def test_linear_complex_pivot(self):
        answer=solve_linear([[0,1j],[2,3]],[1j,7])
        self.assertClose(answer[0],2);self.assertClose(answer[1],1)

    def test_singular_rejected(self):
        with self.assertRaises(CircuitError):solve_linear([[1,2],[2,4]],[3,6])

    def test_bad_dimensions_rejected(self):
        for matrix,vector in [([],[]),([[1,2]],[1]),([[1],[2]],[1,2]),([[1]],[])]:
            with self.subTest(matrix=matrix),self.assertRaises((ValueError,CircuitError)):solve_linear(matrix,vector)

    def test_nonfinite_and_bool_rejected(self):
        for value in [True,float('nan'),float('inf'),complex(0,float('inf'))]:
            with self.subTest(value=value),self.assertRaises((ValueError,TypeError)):finite_complex(value)

    def test_resistor_domain(self):
        for value in [0,-1,True,1j,float('nan')]:
            with self.subTest(value=value),self.assertRaises((ValueError,TypeError)):Circuit([Part('R1','n','0',value)])

    def test_duplicate_names(self):
        with self.assertRaises(ValueError):Circuit([Part('R1','n','0',1),Part('R1','n','0',2)])

    def test_bad_reference_and_same_node(self):
        for parts in [[Part('R1','a','b',1)],[Part('R1','0','0',1)]]:
            with self.assertRaises((ValueError,CircuitError)):Circuit(parts).solve()

    def test_floating_network_rejected(self):
        with self.assertRaises(CircuitError):Circuit([Part('R0','grounded','0',1),Part('R1','a','b',2)]).solve()

    def test_contradictory_sources_rejected(self):
        with self.assertRaises(CircuitError):Circuit([Part('V1','n','0',1),Part('V2','n','0',2)]).solve()

    def test_divider_sign_and_power(self):
        s=dc_circuit('divider').solve()
        self.assertClose(s['voltages']['out'],8);self.assertClose(s['currents']['V1'],-.004)
        self.assertClose(s['powers']['V1'],-.048);self.assertClose(s['powers']['R1'],.016)
        self.assertClose(s['power_sum'],0);self.assertLess(s['relative_residual'],1e-12)

    def test_current_source_direction(self):
        s=Circuit([Part('I1','0','n',.003),Part('R1','n','0',1000)]).solve()
        self.assertClose(s['voltages']['n'],3);self.assertClose(s['currents']['I1'],.003)

    def test_supernode(self):
        s=dc_circuit('supernode').solve()
        self.assertClose(s['voltages']['a'],1.5);self.assertClose(s['voltages']['b'],-.5)

    def test_vcvs(self):self.assertClose(dc_circuit('vcvs').solve()['voltages']['out'],3)
    def test_vccs(self):self.assertClose(dc_circuit('vccs').solve()['voltages']['out'],-2)
    def test_cccs(self):self.assertClose(dc_circuit('cccs').solve()['voltages']['out'],-2)
    def test_ccvs(self):self.assertClose(dc_circuit('ccvs').solve()['voltages']['out'],1)

    def test_control_sensor_required(self):
        with self.assertRaises(ValueError):Circuit([Part('F1','a','0',2,control='R1'),Part('R1','a','0',1)])

    def test_dc_capacitor_open(self):
        s=Circuit([Part('V1','in','0',5),Part('R1','in','out',1000),Part('C1','out','0',1e-6)]).solve()
        self.assertClose(s['voltages']['out'],5);self.assertEqual(s['currents']['C1'],0)

    def test_dc_inductor_short(self):
        s=dc_circuit('dc_inductor').solve();self.assertClose(s['voltages']['out'],0);self.assertClose(s['currents']['L1'],.01)

    def test_random_resistive_conservation(self):
        rng=random.Random(20261130)
        for _ in range(30):
            values=[10**rng.uniform(1,5) for _ in range(4)]
            s=Circuit([Part('V1','in','0',12),Part('R1','in','a',values[0]),Part('R2','a','0',values[1]),Part('R3','a','b',values[2]),Part('R4','b','0',values[3])]).solve()
            self.assertClose(s['currents']['R1'],s['currents']['R2']+s['currents']['R3'])
            self.assertClose(s['currents']['R3'],s['currents']['R4']);self.assertClose(s['power_sum'],0)
            self.assertTrue(0<s['voltages']['b'].real<s['voltages']['a'].real<12)

    def test_mesh_matches_different_formulation(self):
        s=run_lab(6)
        for a,b in zip(s['mesh_current_a'],s['nodal_current_a']):self.assertClose(a,b)

    def test_superposition_not_power(self):
        s=run_lab(8);self.assertClose(s['actual_v'],s['voltage_sum']);self.assertNotAlmostEqual(s['actual_load_w'],s['incorrect_power_sum_w'])

    def test_dependent_port_test_source(self):self.assertClose(run_lab(9)['equivalent_ohm'],2000)
    def test_loaded_divider(self):self.assertClose(divider(12,1000,2000,2000),6)

    def test_first_order_initial_final_tau(self):
        self.assertEqual(first_order(0,2,5,.001),2)
        self.assertClose(first_order(.001,2,5,.001),5-3/math.e)
        self.assertClose(first_order(1,2,5,.001),5)

    def test_first_order_domains(self):
        for t,tau in [(-1,1),(0,0),(0,-1),(float('nan'),1)]:
            with self.assertRaises(ValueError):first_order(t,0,1,tau)

    def test_piecewise_continuity(self):self.assertClose(run_lab(14)['at_switch_v'],run_lab(14)['immediately_after_v'])

    def test_second_order_initial_state_all_regimes(self):
        for alpha in [0,200,1000,2000]:
            s=second_order(0,2,-3,5,alpha,1000);self.assertClose(s['value'],2);self.assertClose(s['derivative'],-3)

    def test_second_order_satisfies_ode(self):
        for alpha in [0,200,1000,2000]:
            t,h=.002,1e-8;s=second_order(t,0,0,1,alpha,1000)
            acceleration=(second_order(t+h,0,0,1,alpha,1000)['derivative']-second_order(t-h,0,0,1,alpha,1000)['derivative'])/(2*h)
            self.assertLess(abs(acceleration+2*alpha*s['derivative']+1000**2*(s['value']-1)),.01)

    def test_near_critical_continuity(self):
        expected=second_order(.001,0,0,1,1000,1000)['value']
        for alpha in [999.9999,1000.0001]:self.assertClose(second_order(.001,0,0,1,alpha,1000)['value'],expected,1e-7)

    def test_lossless_lc(self):
        self.assertClose(second_order(math.pi/1000,0,0,1,0,1000)['value'],2)
        self.assertClose(second_order(2*math.pi/1000,0,0,1,0,1000)['value'],0)

    def test_damped_final_limit(self):
        for alpha in [200,1000,2000]:self.assertClose(second_order(.2,0,0,1,alpha,1000)['value'],1)

    def test_second_order_invalid_domains(self):
        for alpha,w in [(-1,1000),(1,0),(1,-1)]:
            with self.assertRaises(ValueError):second_order(0,0,0,1,alpha,w)

    def test_ac_rc_cutoff(self):
        f=1/(2*math.pi*.001);expected=.5-.5j
        s=Circuit([Part('V1','in','0',1),Part('R1','in','out',1000),Part('C1','out','0',1e-6)]).solve(f)
        self.assertClose(s['voltages']['out'],expected);self.assertClose(rc_transfer(f,1000,1e-6),expected)
        self.assertClose(s['power_sum'],0)

    def test_rc_highpass_limits(self):
        self.assertEqual(rc_transfer(0,1000,1e-6,highpass=True),0)
        self.assertClose(rc_transfer(1e12,1000,1e-6,highpass=True),1,1e-8)

    def test_ac_frequency_positive(self):
        for frequency in [0,-1,float('nan')]:
            with self.assertRaises(ValueError):dc_circuit('divider').solve(frequency)

    def test_rms_sine(self):self.assertClose(run_lab(17)['rms_v'],10)
    def test_rms_dc_offset(self):self.assertClose(rms([3,5,3,1]),math.sqrt(11))

    def test_rms_empty(self):
        with self.assertRaises(ValueError):rms([])

    def test_complex_power_convention(self):
        s=complex_power(120,10*cmath.exp(-1j*math.acos(.8)))
        self.assertClose(s['P'],960);self.assertClose(s['Q'],720);self.assertClose(s['apparent'],1200)
        self.assertClose(s['power_factor'],.8)

    def test_zero_power_factor_undefined(self):self.assertIsNone(complex_power(0,1)['power_factor'])

    def test_compensation(self):self.assertClose(run_lab(19)['parallel_capacitance_f_for_unity'],720/(2*math.pi*60*120**2))

    def test_delta_star_all_ports(self):
        ab,bc,ca=100,200,300;s=delta_to_star(ab,bc,ca)
        for a,b,expected in [('a','b',ab*(bc+ca)/(ab+bc+ca)),('b','c',bc*(ab+ca)/(ab+bc+ca)),('a','c',ca*(ab+bc)/(ab+bc+ca))]:self.assertClose(s[a]+s[b],expected)

    def test_two_port_loaded_gain(self):
        t=two_port_abcd(1000,.001);s=loaded_two_port(t,1000)
        self.assertClose(s['voltage_gain'],1/3);self.assertClose(s['input_impedance'],1500)
        self.assertClose(t[0][0]*t[1][1]-t[0][1]*t[1][0],1)

    def test_transformer_power_and_dot_sign(self):
        s=ideal_transformer(120,.1,12+4j)
        self.assertClose(120*s['I1_into_dot'].conjugate()+s['V2']*s['I2_into_dot'].conjugate(),0)
        self.assertClose(s['reflected_impedance'],1200+400j)

    def test_mutual_and_passivity_limit(self):
        s=coupled_inductors(50,.1,.4,.1,1,0);self.assertClose(s['v2'],10j*math.pi)
        with self.assertRaises(ValueError):coupled_inductors(50,.1,.4,.3,1,0)

    def test_finite_opamp_approaches_ideal(self):
        s=run_lab(22);self.assertClose(s['finite_gain_output_v'],-10,.00002);self.assertLess(abs(s['virtual_input_v']),1e-4)

    def test_project_three_domains(self):
        s=analyze();self.assertClose(s['dc_output_v'],50/11)
        self.assertClose(s['tau_s'],1/1100);self.assertClose(s['cutoff_hz'],1100/(2*math.pi))
        self.assertEqual(len(s['ac_sweep']),61);self.assertEqual(len(s['transient']),161)
        self.assertEqual(s['transient'][0]['voltage_v'],0);self.assertClose(s['power_balance_w'],0)

    def test_export_manifest_and_no_overwrite(self):
        root=Path(__file__).resolve().parent/'.runtime';root.mkdir(exist_ok=True)
        target=root/uuid.uuid4().hex
        try:
            export(target)
            with self.assertRaises(FileExistsError):export(target)
            for name,digest in json.loads((target/'manifest.json').read_text()).items():self.assertEqual(hashlib.sha256((target/name).read_bytes()).hexdigest(),digest)
            with (target/'ac.csv').open(newline='') as f:self.assertEqual(len(list(csv.DictReader(f))),61)
            self.assertIn('not measured',(target/'summary.json').read_text())
        finally:
            if target.exists():
                assert target.resolve().is_relative_to(root.resolve());shutil.rmtree(target)

    def test_all_optional_labs_finite_json(self):
        for number in range(1,25):
            with self.subTest(lab=number):self.assertTrue(json.dumps(run_lab(number),allow_nan=False))


if __name__=='__main__':unittest.main(verbosity=2)
