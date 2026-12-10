import json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from model import breakeven, equal_stakes, price_spread_middle, load_residuals
from scan import find_middles

HERE = os.path.dirname(__file__)


class T(unittest.TestCase):
    def test_breakeven_190(self):
        # $100 each at 1.90: miss -10, hit +180 -> 10/190
        self.assertAlmostEqual(breakeven(1.9, 1.9), 10 / 190, places=6)

    def test_equal_stakes_returns_match(self):
        s1, s2 = equal_stakes(1.8, 2.1)
        self.assertAlmostEqual(s1 * 1.8, s2 * 2.1)

    def test_exact_outcomes(self):
        # fair margin 12, residuals put the result at 12 (hit), 40 (miss), 10 (push on low line)
        r = price_spread_middle(-10, 2.0, 14, 2.0, fair_home_margin=12, residuals=[0, 28, -2])
        self.assertAlmostEqual(r["hit_rate"], 1 / 3)
        self.assertAlmostEqual(r["push_rate"], 1 / 3)
        # hit +100, miss 0, push: leg1 refunded 0 + leg2 wins +50
        self.assertAlmostEqual(r["ev"], (100 + 0 + 50) / 3)

    def test_not_a_middle(self):
        with self.assertRaises(ValueError):
            price_spread_middle(-9.5, 1.9, 9.5, 1.9, residuals=[0])

    def test_real_data_sane(self):
        res = load_residuals()
        self.assertGreater(len(res), 1500)
        r = price_spread_middle(-9.5, 1.9, 15.5, 1.9, residuals=res)
        self.assertTrue(0.03 < r["hit_rate"] < 0.15)

    def test_scan_sample(self):
        rows = find_middles(json.load(open(os.path.join(HERE, "sample_odds.json"))))
        kinds = sorted(r["market"] for r in rows)
        self.assertEqual(kinds, ["spread", "total"])  # broken Book C quotes skipped, no false pairs
        sp = [r for r in rows if r["market"] == "spread"][0]
        self.assertIn("Book A", sp["leg1"]); self.assertIn("Book B", sp["leg2"])
        self.assertEqual(sp["width"], 6)
        self.assertIsNotNone(sp["ev_pct"])


if __name__ == "__main__":
    unittest.main()
