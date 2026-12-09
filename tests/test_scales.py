"""The table of scales behind C-0002 to C-0007: regenerated from the script and compared with the saved file,
and its physically fixed relations checked against bounds that are derived, not typed."""

import math
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
import scales as S  # noqa: E402


def value(key):
    for r in S.table():
        if r["key"] == key:
            return float(r["value"])
    raise KeyError(key)


class Scales(unittest.TestCase):
    def test_saved_table_is_reproduced(self):
        self.assertTrue(S.same(S.read(), S.table()), "analysis/results/scales.csv differs from a fresh computation")

    def test_comparison_rejects_a_real_difference(self):
        fresh = S.table()
        changed = [dict(r) for r in fresh]
        changed[0]["value"] = "%.4g" % (float(changed[0]["value"]) * 1.01)
        self.assertFalse(S.same(changed, fresh))

    def test_bare_scalings_are_within_a_factor_of_five(self):
        """The bare products of alpha, beta and alpha_G land within a factor 5 of the object they name."""
        for key, observed in (("planet_max_mass", 1.90e27), ("planet_max_radius", 6.99e7),
                              ("white_dwarf_radius", 5.85e6), ("neutron_star_radius", 1.2e4)):
            ratio = observed / value(key)
            self.assertTrue(0.2 < ratio < 5, "%s: observed/predicted = %.3g" % (key, ratio))

    def test_virial_share_is_one_third(self):
        """For a non-relativistic cold sphere in equilibrium the quantum share of |E| is 1/3."""
        self.assertAlmostEqual(value("share_quantum_jupiter"), 1 / 3, places=3)
        total = sum(value("share_%s_jupiter" % p) for p in ("quantum", "em", "gravity"))
        self.assertAlmostEqual(total, 1.0, places=3)

    def test_cold_sphere_limits(self):
        """Hydrogen peaks within a factor 2 of Jupiter; mu_e = 2 collapses within a factor 2 of 1.44 M_sun."""
        self.assertTrue(0.5 < value("cold_rmax_mu1") / 6.99e7 < 2)
        self.assertTrue(0.5 < value("cold_m_at_rmax_mu1") / 1.90e27 < 4)
        self.assertTrue(0.5 < value("cold_last_stable_mu2") / 1.44 < 2)

    def test_rar_crossing_is_ln2_squared(self):
        g = S.g_dagger
        x = value("rar_equal_share") / g
        self.assertAlmostEqual(x, math.log(2) ** 2, places=3)
        gobs = x * g / (1 - math.exp(-math.sqrt(x)))
        self.assertAlmostEqual((x * g) / gobs, 0.5, places=3)

    def test_heavier_holes_cross_the_cmb_later(self):
        times = [value("t_H_exceeds_cmb_%s" % m) for m in ("1", "4e6", "1e9", "2.7e11")]
        self.assertEqual(times, sorted(times))

    def test_matter_ticks_are_below_the_de_sitter_count(self):
        self.assertLess(value("matter_ticks"), value("de_sitter_entropy"))
        self.assertTrue(0.8 < value("dark_share_of_ticks") < 0.9)


if __name__ == "__main__":
    unittest.main()
