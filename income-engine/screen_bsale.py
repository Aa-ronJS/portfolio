"""Read a few Bsale category pages and score listings that state a price and a profit.
python3 screen_bsale.py  -> bsale_screen.csv   (a handful of pages per category, with pauses)"""
import re, time, html, requests, pandas as pd
LO, HI = 15_000, 70_000
PACKAGE = r"franchise|new store|licen[cs]e|opportunit|guaranteed|distributorship|start your own|territor|be your own boss|turn[- ]?key setup|no experience"
LOWTOUCH = r"laundr|vending|online|e-?commerce|automat|passive|under management|managed|absentee|home[- ]based|subscription|software|website|self[- ]serv|car wash|storage"
UA = {"User-Agent": "Mozilla/5.0"}
def money(s):
    m = re.search(r"\$\s?([\d,]+(?:\.\d+)?)\s*(k|m|million)?", s or "", re.I)
    if not m: return None
    v = float(m.group(1).replace(",", "")); u = (m.group(2) or "").lower()
    return v * (1e3 if u == "k" else 1e6 if u in ("m", "million") else 1)
def cards(h):
    for blk in re.split(r'data-rt-load="\d+,listing,imp"', h)[1:]:
        t = re.search(r'<h3[^>]*><a href="([^"]+)">(.*?)</a>', blk, re.S)
        if not t: continue
        txt = lambda p: (lambda m: html.unescape(re.sub(r"<[^>]+>", " ", m.group(1))).strip() if m else "")(re.search(p, blk, re.S))
        price = txt(r'pricedisplayx[^>]*>(.*?)</p>'); loc = txt(r'<p class="small">(.*?)</p>')
        lis = [html.unescape(re.sub(r"<[^>]+>", " ", x)) for x in re.findall(r"<li>(.*?)</li>", blk, re.S)]
        to = next((x for x in lis if x.lower().startswith("turnover")), ""); np_ = next((x for x in lis if "profit" in x.lower()), "")
        yield dict(title=html.unescape(t.group(2)), url=t.group(1), location=loc, price_text=price, price=money(price),
                   turnover=money(to), profit=money(np_), profit_text=np_[:120])
if __name__ == "__main__":
    rows, seen, p = [], set(), 1
    while p <= 120:
        r = requests.get("https://bsale.com.au/businesses-for-sale" + (f"/page-{p}" if p > 1 else ""),
                         params={"minprice": LO, "maxprice": HI}, headers=UA, timeout=40)
        got = [x for x in cards(r.text) if x["url"] not in seen] if r.status_code == 200 else []
        if not got: break
        seen.update(x["url"] for x in got); rows += got; p += 1; time.sleep(1.2)
    d = pd.DataFrame(rows)
    d["multiple"] = (d.price / d.profit).round(2)
    d["package"] = d.title.str.contains(PACKAGE, case=False) | d.profit_text.str.contains("potential|projected|forecast|up to", case=False)
    d["low_touch"] = d.title.str.contains(LOWTOUCH, case=False)
    d.to_csv("bsale_screen.csv", index=False)
    print(len(d), "listings;", d.price.notna().sum(), "with a price;", d.profit.notna().sum(), "with a profit figure;", int(d.package.sum()), "look like packages")
