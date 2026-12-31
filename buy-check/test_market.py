import datetime as dt
import os
import sys
import tempfile
import types
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import market as m

T0 = dt.datetime(2026, 1, 10, 12, 0, tzinfo=dt.timezone.utc)


def auction(item_id, price, bids, mins, title="Makita DHP481 drill"):
    end = (T0 + dt.timedelta(minutes=mins)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    return {"itemId": item_id, "title": title, "bidCount": bids,
            "currentBidPrice": {"value": str(price), "currency": "AUD"},
            "itemEndDate": end}


def fixed(item_id, price, title="Makita DHP481 drill"):
    return {"itemId": item_id, "title": title,
            "price": {"value": str(price), "currency": "AUD"}}


class Record(unittest.TestCase):
    def test_auction_is_followed_then_settled_after_it_ends(self):
        s = m.record_query({}, "q", [
            auction("a", 100, 3, 30), auction("b", 90, 0, 30),
            auction("c", 80, 5, 600), auction("d", 70, 2, -5)], [], 0, T0)
        self.assertEqual(s["sold"], {})           # nothing has ended yet
        self.assertEqual(sorted(s["pending"]), ["a", "c"])
        later = T0 + dt.timedelta(hours=7)        # the next look GitHub gives
        s = m.record_query(s, "q", [auction("c", 120, 9, 600)], None, 0,
                           later)
        self.assertEqual(s["sold"]["a"]["p"], 100.0)
        self.assertEqual(s["sold"]["a"]["g"], 30)
        self.assertEqual(s["pending"]["c"]["p"], 120.0)  # price moved up
        s = m.record_query(s, "q", [], None, 0, later + dt.timedelta(days=1))
        self.assertEqual(s["sold"]["c"]["g"], 180)
        self.assertEqual(s["pending"], {})

    def test_vanished_fixed_listing_is_a_sale_next_day(self):
        s = m.record_query({}, "q", [], [fixed("x", 150), fixed("y", 160)],
                           2, T0)
        s = m.record_query(s, "q", [], [fixed("y", 160)], 1,
                           T0 + dt.timedelta(days=1))
        self.assertEqual(s["sold"]["x"]["k"], "gone")
        self.assertNotIn("y", s["sold"])
        self.assertEqual(s["active"], 1)

    def test_vanishing_ignored_when_results_ran_past_one_page(self):
        s = m.record_query({}, "q", [], [fixed("x", 150)], 900, T0)
        s = m.record_query(s, "q", [], [fixed("y", 160)], 900,
                           T0 + dt.timedelta(days=1))
        self.assertEqual(s["sold"], {})

    def test_buy_now_offers_are_remembered_with_postage(self):
        a = fixed("x", 150)
        a["shippingOptions"] = [{"shippingCost": {"value": "10"}}]
        s = m.record_query({}, "q", [], [a, fixed("pickup", 90)], 2, T0)
        self.assertEqual(s["offers"], {"x": {"d": "2026-01-10", "c": 160.0}})
        a["price"]["value"] = "100"   # a price cut counts, first date stays
        s = m.record_query(s, "q", [], [a], 1, T0 + dt.timedelta(days=1))
        self.assertEqual(s["offers"]["x"], {"d": "2026-01-10", "c": 110.0})

    def test_old_sales_age_out(self):
        s = {"sold": {"old": {"p": 1, "d": "2025-01-01", "k": "auction"}}}
        self.assertEqual(m.record_query(s, "q", [], None, 0, T0)["sold"], {})

    def test_foreign_currency_and_bad_dates_are_dropped(self):
        bad = auction("a", 100, 3, 30)
        bad["currentBidPrice"]["currency"] = "USD"
        worse = auction("b", 100, 3, 30)
        worse["itemEndDate"] = "soon"
        s = m.record_query({}, "q", [bad, worse], [], 0, T0)
        self.assertEqual((s["sold"], s["pending"]), ({}, {}))


class Numbers(unittest.TestCase):
    def test_learning_until_two_weeks(self):
        n, days = m.numbers({"first_seen": "2026-01-01", "sold": {}},
                            "2026-01-10")
        self.assertIsNone(n)
        self.assertEqual(days, 9)

    def test_scales_to_ninety_days(self):
        sold = {str(i): {"p": 100 + i, "d": "2026-01-20", "k": "auction"}
                for i in range(10)}
        n, _ = m.numbers({"first_seen": "2026-01-01", "sold": sold,
                          "active": 12}, "2026-01-31")
        self.assertEqual(n["sold_count"], 30)  # 10 in 30 days
        self.assertEqual(n["active_count"], 12)
        self.assertEqual(len(n["prices"]), 10)


class Postage(unittest.TestCase):
    def test_cheapest_option_or_none_for_pickup_only(self):
        self.assertIsNone(m.postage_of({}))
        self.assertEqual(m.postage_of({"shippingOptions": [
            {"shippingCost": {"value": "12.50"}},
            {"shippingCost": {"value": "0.00"}}, {"shippingCost": {}}]}), 0.0)


class Relevance(unittest.TestCase):
    def test_all_words_needed_and_wrecks_excluded(self):
        self.assertTrue(m.relevant("makita dhp481", "MAKITA DHP481 18V"))
        self.assertFalse(m.relevant("makita dhp481", "Makita DHP458"))
        self.assertFalse(m.relevant("makita dhp481",
                                    "Makita DHP481 for parts"))


class Collect(unittest.TestCase):
    def test_end_to_end_with_a_fake_ebay(self):
        calls = []

        def fake(method, url, headers, body=None):
            calls.append(url)
            if "oauth2/token" in url:
                self.assertTrue(headers["Authorization"].startswith("Basic "))
                return {"access_token": "tok"}
            self.assertEqual(headers["Authorization"], "Bearer tok")
            self.assertEqual(headers["X-EBAY-C-MARKETPLACE-ID"], "EBAY_AU")
            if "AUCTION" in url:
                return {"total": 2, "itemSummaries": [
                    auction("a", 100, 3, 30),
                    auction("z", 5, 9, 30, title="unrelated thing")]}
            return {"total": 1, "itemSummaries": [fixed("x", 150)]}

        with tempfile.TemporaryDirectory() as d:
            watch = os.path.join(d, "watch.txt")
            with open(watch, "w") as f:
                f.write("# tools\nmakita dhp481\n\nMakita DHP481\n")
            old = (m.DATA, dict(os.environ))
            m.DATA = os.path.join(d, "market")
            os.environ.update(EBAY_CLIENT_ID="id", EBAY_CLIENT_SECRET="s")
            try:
                m.cmd_collect(types.SimpleNamespace(watch=watch), fake, T0)
                state = m.load("makita-dhp481.json", None)
            finally:
                m.DATA = old[0]
                os.environ.clear()
                os.environ.update(old[1])
        self.assertEqual(list(state["pending"]), ["a"])
        self.assertEqual(state["active"], 2)
        self.assertEqual(len(calls), 3)  # token, auctions, fixed: no dupes


class Backtest(unittest.TestCase):
    RULES = dict(m.verdict.DEFAULT_RULES)

    def test_parse_and_arithmetic(self):
        text = """
        # pasted from Product Research
        == amp x | sold 200 | sell-through 64
        $250 + 10
        250 + 0
        90 + 10      # went cheap
        260
        240 + 15
        == dud y | sold 40 | sell-through 8
        100 + 5
        """
        qs = m.parse_history(text)
        self.assertEqual(qs[0]["rows"][0], (250.0, 10.0))
        self.assertEqual((qs[0]["total"], qs[0]["st"]), (200, 64.0))
        amp, dud = m.backtest(qs, self.RULES)
        self.assertEqual(amp["top"], 108)        # 250 * 0.866 * 0.5
        # 1 of 5 sampled sales was under $108 delivered; 200 sold in 90 days
        self.assertAlmostEqual(amp["per_week"], 0.2 * 200 / (90 / 7.0), 2)
        self.assertAlmostEqual(amp["profit"], 250 * 0.866 - 13.5 - 100, 1)
        self.assertEqual(dud["verdict"], "SKIP")
        self.assertEqual(dud["per_week"], 0.0)

    def test_nothing_cheap_enough_is_zero_not_an_error(self):
        qs = m.parse_history("== amp x | sold 50 | sell-through 80\n"
                             + "\n".join(["250 + 10"] * 6))
        self.assertEqual(m.backtest(qs, self.RULES)[0]["per_week"], 0.0)


class SelfTest(unittest.TestCase):
    def run_it(self, fake):
        import contextlib
        import io
        old = dict(os.environ)
        os.environ.update(EBAY_CLIENT_ID="id", EBAY_CLIENT_SECRET="s")
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                m.cmd_selftest(types.SimpleNamespace(watch="/nonexistent"),
                               fake)
        finally:
            os.environ.clear()
            os.environ.update(old)
        return out.getvalue()

    def test_pass_and_refused_keys(self):
        def good(method, url, headers, body=None):
            if "oauth2" in url:
                return {"access_token": "t"}
            return {"total": 1, "itemSummaries": [fixed("x", 150)]}
        self.assertIn("Self-test passed.", self.run_it(good))

        def refused(method, url, headers, body=None):
            raise m.urllib.error.URLError("HTTP 401 from eBay: invalid_client")
        with self.assertRaises(SystemExit) as e:
            self.run_it(refused)
        self.assertIn("exemption", str(e.exception))

    def test_unexpected_response_shape_fails_loudly(self):
        def odd(method, url, headers, body=None):
            if "oauth2" in url:
                return {"access_token": "t"}
            return {"total": 1, "itemSummaries": [
                {"itemId": "x", "title": "Makita DHP481 drill"}]}
        with self.assertRaises(SystemExit):
            self.run_it(odd)


class Supply(unittest.TestCase):
    def test_counts_only_what_a_top_price_bid_would_have_won(self):
        import contextlib
        import io
        with tempfile.TemporaryDirectory() as d:
            old = m.DATA
            m.DATA = os.path.join(d, "market")
            watch = os.path.join(d, "watch.txt")
            ledger = os.path.join(d, "ledger.csv")
            with open(watch, "w") as f:
                f.write("amp x\n")
            m.verdict.write_ledger([{
                "id": 1, "date": "2026-01-20", "item": "amp x",
                "query": "amp x", "max_buy": 100, "verdict": "BUY"}], ledger)
            m.save("amp-x.json", {"first_seen": "2026-01-01", "offers": {
                "b1": {"d": "2026-01-05", "c": 90},
                "dear": {"d": "2026-01-05", "c": 140},
                "old": {"d": "2025-10-01", "c": 90}}, "sold": {
                "won": {"p": 80, "s": 15, "d": "2026-01-18", "k": "auction",
                        "g": 40},
                "late": {"p": 20, "s": 15, "d": "2026-01-18", "k": "auction",
                         "g": 400},
                "dear": {"p": 95, "s": 15, "d": "2026-01-18", "k": "auction"},
                "nopost": {"p": 10, "s": None, "d": "2026-01-18",
                           "k": "auction"},
                "gone": {"p": 50, "d": "2026-01-18", "k": "gone"}}})

            out = io.StringIO()
            try:
                with contextlib.redirect_stdout(out):
                    m.cmd_supply(types.SimpleNamespace(
                        ledger=ledger, watch=watch, date="2026-01-22"))
            finally:
                m.DATA = old
        text = out.getvalue()
        self.assertIn("(1 buy-now, 1 winnable auctions)", text)
        self.assertIn("Supply: 0.7 buys a week", text)  # 2 over 3 weeks
        self.assertIn("Short.", text)
        self.assertIn("1 auctions closed more than 120 minutes", text)


if __name__ == "__main__":
    unittest.main()
