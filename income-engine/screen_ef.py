"""Score Empire Flippers' public for-sale feed against the buy rules in
reports/Income engine plan.md.  python3 screen_ef.py  -> ef_screen.csv"""
import ast, json, datetime as dt, requests, pandas as pd
API = "https://api.empireflippers.com/api/v1/listings/list"
AUD = 1.0 / 0.66          # rough USD->AUD; prices are listed in USD
TODAY = dt.date.today()
def fetch():
    out, page = [], 1
    while True:
        d = requests.get(API, params={"limit": 100, "page": page, "listing_status": "For Sale"},
                         headers={"User-Agent": "Mozilla/5.0"}, timeout=60).json()["data"]
        out += d["listings"]
        if page >= d["pages"]: return out
        page += 1
def lst(v):
    try: return ast.literal_eval(v) if isinstance(v, str) else (v or [])
    except Exception: return []
def score(x):
    price, prof = x["listing_price"] or 0, x["average_annual_net_profit"] or 0
    mons = [m["monetization"] for m in lst(x["monetizations"])]
    ms = sorted(lst(x["metrics"]), key=lambda m: m["month"])
    p = [float(m["net_profit"] or 0) for m in ms]
    last3, prev3 = sum(p[-3:]), sum(p[-6:-3]) if len(p) >= 6 else None
    yoy = (sum(p[-3:]) / sum(p[-15:-12]) - 1) if len(p) >= 15 and sum(p[-15:-12]) > 0 else None
    age = (TODAY - dt.date.fromisoformat(x["first_made_money_at"][:10])).days / 365.25 if x.get("first_made_money_at") else None
    mult = price / prof if prof > 0 else None
    fails = []
    if mult is None or mult > 2.5: fails.append("price over 2.5x")
    if age is None or age < 2: fails.append("under 24 months")
    falling = (yoy < -0.15) if yoy is not None else bool(prev3 and last3 < 0.85 * prev3)   # year-on-year where there is history, so seasons don't count
    if (x.get("net_profit_trend_percent") or 0) < 0 or falling: fails.append("profit falling")
    if mons and all(m in ("Amazon FBA", "Amazon KDP", "YouTube", "Amazon FBM", "Amazon Merch") for m in mons): fails.append("one platform is all the sales")
    if any(m in ("Display Advertising", "Affiliate", "Amazon Associates") for m in mons): fails.append("lives on search traffic or ads")
    if (x.get("hours_worked_per_week") or 99) > 5: fails.append("over 5 hours a week")
    return dict(number=x["listing_number"], title=x["public_title"], type=" + ".join(mons), price_usd=price, price_aud=round(price * AUD),
                profit_usd_yr=prof, multiple=round(mult, 2) if mult else None, age_years=round(age, 1) if age else None,
                profit_trend_pct=x.get("net_profit_trend_percent"), last3_vs_prev3=round(last3 / prev3 - 1, 2) if prev3 else None,
                last3_vs_year_ago=round(yoy, 2) if yoy is not None else None, hours_week=x.get("hours_worked_per_week"),
                days_listed=x.get("days_on_marketplace"), reason=x.get("reason_for_sale"), fails="; ".join(fails), n_fail=len(fails),
                url=f"https://app.empireflippers.com/listing/{x['listing_number']}")
if __name__ == "__main__":
    L = fetch(); df = pd.DataFrame([score(x) for x in L]).sort_values(["n_fail", "multiple"])
    df.to_csv("ef_screen.csv", index=False)
    print(len(df), "for sale; price USD quartiles", df.price_usd.quantile([.1, .25, .5, .75]).round().tolist(), "median multiple", df.multiple.median())
    print("fail counts:", pd.Series("; ".join(df.fails).split("; ")).value_counts().to_dict())
    print("pass all:", (df.n_fail == 0).sum(), " one fail:", (df.n_fail == 1).sum())
    pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 60)
    c = ["number", "title", "type", "price_aud", "multiple", "age_years", "profit_trend_pct", "last3_vs_prev3", "hours_week", "fails"]
    print(df[df.n_fail <= 1][c].to_string(index=False))
    print("\nCheapest 15:"); print(df.sort_values("price_usd").head(15)[c].to_string(index=False))
