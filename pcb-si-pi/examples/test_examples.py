from math import pi, sqrt
from unittest import TestCase

from board_report import scenarios
from interconnect import LineCase, bounce, reflection, tdr_inverse
from pdn import BAND_HZ, BULK, CONFIGS, TARGET_OHM, Branch, impedance, sweep


class SignalTests(TestCase):
    def test_reflection_limits(self):
        self.assertEqual(reflection(None, 50), 1)
        self.assertEqual(reflection(0, 50), -1)
        self.assertEqual(reflection(50, 50), 0)
        self.assertAlmostEqual(reflection(75, 50), 0.2)

    def test_open_load_with_and_without_source_matching(self):
        matched = bounce(LineCase(180, 50, None))
        self.assertEqual(matched['launch_v'], 0.5)
        self.assertEqual(matched['first_load_v'], 1)
        self.assertTrue(all(v == 1 for _, v in matched['load'][1:]))
        unmatched = bounce(LineCase(180, 10, None), steps=80)
        self.assertAlmostEqual(unmatched['first_load_v'], 5 / 3)
        self.assertAlmostEqual(unmatched['load'][-1][1], 1)
        self.assertAlmostEqual(unmatched['source'][-1][1], 1)

    def test_matched_load_removes_reflection_but_keeps_division(self):
        result = bounce(LineCase(60, 10, 50))
        self.assertAlmostEqual(result['dc_load_v'], 5 / 6)
        self.assertAlmostEqual(result['source'][-1][1], 5 / 6)
        self.assertAlmostEqual(result['load'][-1][1], 5 / 6)

    def test_length_changes_time_not_amplitude(self):
        short = bounce(LineCase(60, 10, None))
        long = bounce(LineCase(180, 10, None))
        self.assertAlmostEqual(long['delay_ns'], 3 * short['delay_ns'])
        self.assertEqual(long['first_load_v'], short['first_load_v'])

    def test_tdr_uses_round_trip(self):
        distance, z = tdr_inverse(1.2, 0.2)
        self.assertAlmostEqual(distance, 99)
        self.assertAlmostEqual(z, 75)
        self.assertAlmostEqual(tdr_inverse(0.8, -0.25)[1], 30)
        with self.assertRaises(ValueError):
            tdr_inverse(1.2, 1)


class PowerTests(TestCase):
    def test_capacitor_resonance(self):
        omega = 1 / sqrt(BULK.c_f * BULK.esl_h)
        self.assertAlmostEqual(BULK.impedance(omega).real, BULK.esr_ohm)
        self.assertAlmostEqual(BULK.impedance(omega).imag, 0)

    def test_parallel_branches_create_a_peak_and_damping_reduces_it(self):
        bulk, local, damped = (sweep(name) for name in ('bulk', 'local', 'damped'))
        self.assertGreater(local['peak_ohm'], bulk['peak_ohm'])
        self.assertGreater(local['peak_ohm'], TARGET_OHM)
        self.assertFalse(local['meets_sampled_target'])
        self.assertTrue(damped['meets_sampled_target'])
        self.assertTrue(8e6 < local['peak_hz'] < 10e6)

    def test_sampling_contains_both_band_edges(self):
        result = sweep('bulk')
        frequencies = [f for f, _ in result['points']]
        self.assertTrue(set(BAND_HZ) <= set(frequencies))
        self.assertEqual(len(scenarios()['si']), 8)
        self.assertEqual(len(scenarios()['tdr']), 4)
        self.assertAlmostEqual(abs(impedance(1.0, CONFIGS['bulk'])), 0.025)

    def test_invalid_parameters(self):
        with self.assertRaises(ValueError):
            Branch(-100e-9, 0.1, 1e-9)
        with self.assertRaises(ValueError):
            impedance(0, ())
        with self.assertRaises(ValueError):
            LineCase(0, 50, None)
