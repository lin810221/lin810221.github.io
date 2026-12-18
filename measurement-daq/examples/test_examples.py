from dataclasses import replace
from unittest import TestCase

from pt100 import (
    Calibration, LSB_V, decode_word, encode_word, fit_calibration, replay,
    report, resistance_at, temperature_at, verify_calibration, voltage_to_code,
)
from pt100_report import alias_demo


class MeasurementTests(TestCase):
    def test_big_endian_signed_codes(self):
        for code, word in [(-32768, '8000'), (-1, 'FFFF'), (0, '0000'), (32767, '7FFF'), (258, '0102')]:
            self.assertEqual(encode_word(code), word)
            self.assertEqual(decode_word(word), code)
        for word in ['FF', 'FFFFFF', 'FZ00']:
            with self.assertRaises(ValueError):
                decode_word(word)

    def test_ideal_bipolar_quantizer(self):
        self.assertEqual(LSB_V, 7.8125e-6)
        self.assertEqual(voltage_to_code(0.300), 32767)
        self.assertEqual(voltage_to_code(-0.300), -32768)
        self.assertEqual(voltage_to_code(-LSB_V), -1)

    def test_pt100_positive_temperature_round_trip(self):
        self.assertAlmostEqual(resistance_at(25), 109.73465625)
        for c in range(51):
            self.assertAlmostEqual(temperature_at(resistance_at(c)), c)
        for r in [99, 200]:
            with self.assertRaises(ValueError):
                temperature_at(r)

    def test_gain_and_offset_correction_on_independent_anchors(self):
        results = verify_calibration(fit_calibration())
        self.assertEqual([row['reference_c'] for row in results], [10, 25, 40])
        for row in results:
            self.assertLess(abs(row['error_after_c']), 0.02)
            self.assertGreater(abs(row['error_before_c']), 0.9)
        for anchors in [(0, 0), (1, 0), (0, 32768)]:
            with self.assertRaises(ValueError):
                Calibration(*anchors)

    def test_nominal_report_combines_uncertainty_components(self):
        result = report(replay('nominal'), fit_calibration())
        self.assertEqual(result['valid'], 20)
        self.assertEqual(result['status'], 'within-interval')
        self.assertAlmostEqual((result['expanded_u_c'] / 2)**2 - result['u_a_c']**2, 0.01)

    def test_drift_and_quality_faults_take_different_paths(self):
        calibration = fit_calibration()
        drift = report(replay('drift'), calibration)
        self.assertEqual(drift['valid'], 20)
        self.assertEqual(drift['status'], 'reference-check')
        self.assertGreater(drift['error_c'], drift['expanded_u_c'])
        gaps = report(replay('gaps'), calibration)
        self.assertEqual(gaps['received'], 19)
        self.assertEqual(gaps['missing'], [7])
        self.assertEqual(gaps['overrange'], [13])
        self.assertEqual(gaps['valid'], 18)
        self.assertEqual(gaps['status'], 'quality-check')

    def test_invalid_metadata_and_outside_calibration_cannot_silently_enter_average(self):
        calibration = fit_calibration()
        rows = replay('nominal')
        self.assertEqual(
            report([replace(rows[0], raw_hex='7FFF'), *rows[1:]], calibration)['outside_calibration'],
            [0],
        )
        for change in ({'time_ns': 7}, {'calibration_id': 'old'}, {'flag': 'unknown'}, {'seq': 1}):
            with self.assertRaises(ValueError):
                report([replace(rows[0], **change), *rows[1:]], calibration)

    def test_alias_signed_wave_has_same_samples(self):
        for rate, expected in ((10, 3), (20, 7)):
            data = alias_demo(13, rate)
            self.assertEqual(data['alias_hz'], expected)
            for t, sample in data['samples']:
                at_sample = next(point for point in data['curves'] if point[0] == t)
                self.assertAlmostEqual(at_sample[1], sample)
                self.assertAlmostEqual(at_sample[2], sample)
