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
    def test_only_bid_auctions_in_their_last_hour_count(self):
        s = m.record_query({}, "q", [
            auction("a", 100, 3, 30), auction("b", 90, 0, 30),
            auction("c", 80, 5, 300), auction("d", 70, 2, -5)], [], 0, T0)
        self.assertEqual(list(s["sold"]), ["a"])
        self.assertEqual(s["sold"]["a"]["p"], 100.0)

    def test_later_look_updates_the_price(self):
        s = m.record_query({}, "q", [auction("a", 100, 3, 60)], [], 0, T0)
        s = m.record_query(s, "q", [auction("a", 130, 6, 60)], None, 0, T0)
        self.assertEqual(s["sold"]["a"]["p"], 130.0)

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

    def test_old_sales_age_out(self):
        s = {"sold": {"old": {"p": 1, "d": "2025-01-01", "k": "auction"}}}
        self.assertEqual(m.record_query(s, "q", [], None, 0, T0)["sold"], {})

    def test_foreign_currency_and_bad_dates_are_dropped(self):
        bad = auction("a", 100, 3, 30)
        bad["currentBidPrice"]["currency"] = "USD"
        worse = auction("b", 100, 3, 30)
        worse["itemEndDate"] = "soon"
        self.assertEqual(m.record_query({}, "q", [bad, worse], [], 0,
                                        T0)["sold"], {})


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
        self.assertEqual(list(state["sold"]), ["a"])
        self.assertEqual(state["active"], 2)
        self.assertEqual(len(calls), 3)  # token, auctions, fixed: no dupes


if __name__ == "__main__":
    unittest.main()
