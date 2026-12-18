from math import isclose
from unittest import TestCase

from buck import Case, estimate, switching_waveform
from design import sweep


class BuckTests(TestCase):
    def test_nominal_hand_calculation(self):
        row = estimate(Case(12, 1, 15e-6, 44e-6))
        self.assertAlmostEqual(row.duty, 5 / 12)
        self.assertAlmostEqual(row.ripple_a, 7 / 18)
        self.assertAlmostEqual(row.peak_a, 1 + 7 / 36)
        self.assertAlmostEqual(row.hold_up_drop_v, 0.13287272727272728)
        self.assertTrue(row.passes)

    def test_dcm_excludes_ccm_only_predictions(self):
        case = Case(15, 0.3, 10e-6, 44e-6)
        row = estimate(case)
        self.assertLess(row.valley_a, 0)
        self.assertIsNone(row.efficiency)
        self.assertIsNone(row.ripple_bound_v)
        with self.assertRaises(ValueError):
            switching_waveform(case)

    def test_loss_budget_closes(self):
        case = Case(12, 1, 15e-6, 44e-6)
        row = estimate(case)
        self.assertEqual(len(row.losses_w), 5)
        self.assertAlmostEqual(row.losses_w["gate_drive"], 0.075)
        self.assertAlmostEqual(row.losses_w["overlap"], 0.09)
        self.assertAlmostEqual(5 / row.efficiency - 5, sum(row.losses_w.values()))

    def test_declared_corner_limits(self):
        rows = list(sweep())
        self.assertEqual(len(rows), 36)
        nominal_part = [r for r in rows if (r["l_uh"], r["c_uf"]) == (15, 44)]
        self.assertEqual(len(nominal_part), 6)
        self.assertTrue(all(r["passes"] for r in nominal_part))
        self.assertFalse(any(r["passes"] for r in rows if r["c_uf"] == 22))
        peak = next(r for r in rows if (r["vin"], r["current"], r["l_uh"], r["c_uf"]) == (15, 1, 10, 44))
        self.assertGreater(peak["peak_a"], 1.3)
        self.assertFalse(peak["passes"])

    def test_integrator_closes_current_and_charge(self):
        case = Case(12, 1, 15e-6, 44e-6, esr=0.0)
        row = estimate(case)
        waveform = switching_waveform(case)
        self.assertAlmostEqual(waveform[-1][0], 1 / case.frequency)
        self.assertAlmostEqual(waveform[0][1], waveform[-1][1])
        self.assertAlmostEqual(waveform[0][2], waveform[-1][2])
        voltage = [p[2] for p in waveform]
        self.assertAlmostEqual(max(voltage) - min(voltage), row.ripple_bound_v)

    def test_waveform_uses_peak_and_bound(self):
        case = Case(15, 1, 15e-6, 44e-6)
        row = estimate(case)
        wave = switching_waveform(case)
        self.assertTrue(isclose(max(p[1] for p in wave), row.peak_a))
        self.assertLess(max(p[2] for p in wave) - min(p[2] for p in wave), row.ripple_bound_v)

    def test_invalid_physical_inputs(self):
        for spec in (
            (5, 1, 15e-6, 44e-6), (12, 0, 15e-6, 44e-6),
            (12, 1, -15e-6, 44e-6), (12, 1, 15e-6, float("nan")),
        ):
            with self.assertRaises(ValueError):
                Case(*spec)
