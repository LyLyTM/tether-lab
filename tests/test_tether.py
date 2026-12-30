import unittest
from fractions import Fraction

from tether_lab import (
    BROWSE_GAIN, MUSIQUE_GAIN, baseline_ceiling, claimed_comparisons,
    error_cut, gain_ratio, min_relative_gain, n_for_zero_bound,
    pointer_break_even, reported_gain_share, rounding_interval, settings,
    sign_test_p_toy, zero_event_upper_bound,
)


class TestTetherAudit(unittest.TestCase):
    def test_grid(self):
        self.assertEqual(settings(), 6)
        self.assertEqual(claimed_comparisons(), 84)

    def test_sign_test_toy(self):
        self.assertEqual(sign_test_p_toy(84), Fraction(1, 2 ** 84))
        self.assertLess(float(sign_test_p_toy(84)), 1e-25)

    def test_reported_share(self):
        # Gains printed for 1 of 2 backbones, 2 of 3 benchmarks.
        self.assertEqual(reported_gain_share(), Fraction(1, 3))

    def test_baseline_ceilings(self):
        self.assertEqual(baseline_ceiling(BROWSE_GAIN), Fraction(6701, 100))
        self.assertEqual(baseline_ceiling(MUSIQUE_GAIN), Fraction(7965, 100))

    def test_min_relative_gains(self):
        self.assertEqual(min_relative_gain(BROWSE_GAIN), Fraction(3299, 6701))
        self.assertAlmostEqual(float(min_relative_gain(BROWSE_GAIN)), 0.4923, places=4)
        self.assertEqual(min_relative_gain(MUSIQUE_GAIN), Fraction(2035, 7965))
        self.assertAlmostEqual(float(min_relative_gain(MUSIQUE_GAIN)), 0.2555, places=4)

    def test_error_cut_range(self):
        # Baseline 0 -> cut equals the gain; baseline at ceiling -> 100%.
        self.assertEqual(error_cut(BROWSE_GAIN, Fraction(0)), Fraction(3299, 10000))
        self.assertEqual(error_cut(BROWSE_GAIN, Fraction(6701, 100)), Fraction(1))
        with self.assertRaises(ValueError):
            error_cut(BROWSE_GAIN, Fraction(70))

    def test_gain_ratio_and_difference(self):
        self.assertEqual(gain_ratio(), Fraction(3299, 2035))
        self.assertEqual(BROWSE_GAIN - MUSIQUE_GAIN, Fraction(316, 25))

    def test_rounding_intervals(self):
        lo, hi = rounding_interval(BROWSE_GAIN)
        self.assertEqual((lo, hi), (Fraction(6597, 200), Fraction(6599, 200)))
        lo, hi = rounding_interval(MUSIQUE_GAIN)
        self.assertEqual(hi - lo, Fraction(1, 100))

    def test_zero_leakage_bound_needs_n(self):
        self.assertAlmostEqual(zero_event_upper_bound(100), 0.02951, places=4)
        self.assertAlmostEqual(zero_event_upper_bound(1000), 0.00299, places=4)
        self.assertEqual(n_for_zero_bound(0.01), 299)
        self.assertEqual(n_for_zero_bound(0.001), 2995)
        with self.assertRaises(ValueError):
            zero_event_upper_bound(0)

    def test_pointer_break_even(self):
        # Span 500, pointer 10, summary 50: tie at p = 40/500 = 8%.
        self.assertEqual(pointer_break_even(500, 10, 50), Fraction(2, 25))
        # Summary cheaper than pointer alone: tether never wins on tokens.
        self.assertLess(pointer_break_even(500, 60, 50), 0)


if __name__ == "__main__":
    unittest.main()
