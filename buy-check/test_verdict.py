import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verdict as v

R = dict(v.DEFAULT_RULES, fee_rate=0.0, min_profit=30, max_cost_share=0.34,
         strong_cost_share=0.34, overhead_per_sale=15)
GOOD = [95, 110, 89, 120, 105, 100, 99]


class Decide(unittest.TestCase):
    def test_strong_demand_buys_off_median(self):
        r = v.decide(R, prices=GOOD, sold_count=41, active_count=30, ask=25)
        self.assertEqual(r["verdict"], "BUY")
        self.assertEqual(r["max_buy"], 34)  # 100 * 0.34

    def test_ask_over_top_price_becomes_offer(self):
        r = v.decide(R, prices=GOOD, sold_count=41, active_count=30, ask=60)
        self.assertEqual(r["verdict"], "OFFER")
        self.assertIn("OFFER $34", r["line"])

    def test_no_ask_gives_ceiling(self):
        r = v.decide(R, prices=GOOD, sold_count=41, active_count=30)
        self.assertIn("BUY under $34", r["line"])

    def test_too_few_sold_skips(self):
        r = v.decide(R, prices=[500, 480], active_count=1, ask=5)
        self.assertEqual(r["verdict"], "SKIP")
        self.assertEqual(r["reason"], "too few sold")

    def test_low_sell_through_skips(self):
        r = v.decide(R, prices=GOOD, sold_count=10, active_count=200, ask=1)
        self.assertEqual(r["reason"], "low sell-through")

    def test_moderate_demand_prices_off_cheap_end(self):
        r = v.decide(R, prices=GOOD, sold_count=30, active_count=100)
        self.assertEqual(r["verdict"], "BUY")
        self.assertLess(r["price_used"], r["median"])

    def test_cheap_item_fails_profit_floor(self):
        r = v.decide(R, prices=[12, 15, 14, 13, 16], sold_count=300,
                     active_count=50, ask=1)
        self.assertEqual(r["reason"], "no margin")

    def test_profit_floor_binds_before_cost_share(self):
        # $40 item: a third would be $13, but $30 profit leaves only $10
        r = v.decide(R, prices=[40] * 6, active_count=2)
        self.assertEqual(r["max_buy"], 10)

    def test_bulky_needs_strong_demand(self):
        r = v.decide(R, prices=GOOD, sold_count=30, active_count=100,
                     bulky=True)
        self.assertEqual(r["reason"], "bulky, moderate demand")

    def test_premium_lowers_the_bid(self):
        r = v.decide(R, prices=GOOD, sold_count=41, active_count=30,
                     premium=0.20)
        self.assertEqual(r["max_buy"], 28)  # 34 / 1.2
        self.assertLessEqual(r["max_buy"] * 1.2, 34)

    def test_nothing_active_is_strong(self):
        r = v.decide(R, prices=GOOD, active_count=0)
        self.assertEqual(r["verdict"], "BUY")

    def test_product_research_numbers_without_price_list(self):
        r = v.decide(R, sold_count=41, sell_through=62, typical=100)
        self.assertEqual(r["max_buy"], 34)

    def test_strong_demand_gets_the_bigger_share_and_fees_come_off(self):
        rules = dict(R, fee_rate=0.134, strong_cost_share=0.5, min_profit=60)
        r = v.decide(rules, prices=[250] * 8, sold_count=40, active_count=20)
        self.assertEqual(r["max_buy"], 108)   # 250 * 0.866 * 0.5
        slow = v.decide(rules, prices=[250] * 8, sold_count=40,
                        active_count=100)
        self.assertEqual(slow["max_buy"], 73)  # 216.5 * 0.34

    def test_postage_to_you_comes_off_the_price(self):
        r = v.decide(R, prices=GOOD, sold_count=41, active_count=30,
                     ship_in=12, ask=25)
        self.assertEqual(r["max_buy"], 22)
        self.assertEqual(r["verdict"], "OFFER")

    def test_missing_data_never_says_buy(self):
        self.assertEqual(v.decide(R)["verdict"], "SKIP")
        self.assertEqual(v.decide(R, prices=GOOD)["verdict"], "SKIP")
        self.assertEqual(v.decide(R, prices=[0, -5, 0, 0, 0, 0],
                                  active_count=1)["verdict"], "SKIP")


class Ledger(unittest.TestCase):
    def run_cli(self, *args):
        cmd = [sys.executable, v.__file__, "--ledger", self.path,
               "--date", self.today] + list(args)
        env = dict(os.environ, BUYCHECK_RULES=self.rules)
        return subprocess.run(cmd, capture_output=True, text=True, env=env)

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "ledger.csv")
        self.today = "2026-01-01"
        self.rules = os.path.join(self.dir.name, "pinned.json")
        with open(self.rules, "w") as f:
            json.dump(R, f)

    def tearDown(self):
        self.dir.cleanup()

    def test_round_trip(self):
        out = self.run_cli("check", "--item", "Drill, skin only", "--sold",
                           "$95,110,89,120,105,100,99", "--sold-count", "41",
                           "--active-count", "30", "--ask", "25")
        self.assertIn("BUY at $25", out.stdout)
        self.assertIn("Check #1", out.stdout)
        self.assertIn("Logged", self.run_cli("bought", "1", "25").stdout)
        self.today = "2026-01-20"
        self.assertIn("Profit $80", self.run_cli("sold", "1", "105").stdout)
        rev = self.run_cli("review").stdout
        self.assertIn("1 bought, 1 sold", rev)
        self.assertIn("19 days", rev)

    def test_review_flags_stuck_stock_and_overpaying(self):
        self.run_cli("check", "--item", "Lamp", "--sold",
                     "95,110,89,120,105", "--active-count", "8")
        self.assertIn("over the top price",
                      self.run_cli("bought", "1", "80").stdout)
        self.today = "2026-04-01"
        rev = self.run_cli("review").stdout
        self.assertIn("Sitting more than 60 days", rev)
        self.assertIn("1 bought against the verdict", rev)

    def test_bolo_lists_passes_and_expires(self):
        self.assertIn("empty", self.run_cli("bolo").stdout)
        self.run_cli("check", "--item", "Drill", "--query", "makita dhp481",
                     "--sold", "95,110,89,120,105", "--active-count", "4")
        self.run_cli("check", "--item", "Junk", "--sold", "5,6,7,8,9",
                     "--active-count", "2")
        out = self.run_cli("bolo").stdout
        self.assertIn("$35", out)
        self.assertIn("Drill", out)
        self.assertNotIn("Junk", out)
        self.today = "2026-03-01"
        self.assertIn("empty", self.run_cli("bolo").stdout)

    def test_week_scorecard(self):
        for name in ("Amp", "Lens"):
            self.run_cli("check", "--item", name, "--sold",
                         "150,160,140,150,155", "--active-count", "4")
        self.run_cli("bought", "1", "45")
        self.run_cli("bought", "2", "40")
        self.today = "2026-01-25"
        self.run_cli("sold", "1", "150")
        out = self.run_cli("week").stdout
        self.assertIn("Profit   $90 of $1000", out)  # 150-45-15
        stock = self.run_cli("stock").stdout
        self.assertIn("#2  Lens  paid $40  list at $127  LIST NOW", stock)
        self.run_cli("listed", "2")
        self.assertIn("listed  (15% drop)", self.run_cli("stock").stdout)
        self.assertIn("LOW Bought   0 of 14", out)
        self.assertIn("1 items, $40 tied up", out)
        self.assertIn("#2 Lens, 24 days: drop 15%", out)
        self.today = "2026-03-10"
        self.assertIn("clear it this week", self.run_cli("week").stdout)

    def test_unknown_id_is_a_plain_message(self):
        out = self.run_cli("bought", "9", "5")
        self.assertIn("No check #9", out.stderr)

    def test_broken_rules_file_falls_back(self):
        bad = os.path.join(self.dir.name, "rules.json")
        with open(bad, "w") as f:
            f.write("{not json")
        self.assertEqual(v.load_rules(bad), v.DEFAULT_RULES)


if __name__ == "__main__":
    unittest.main()
