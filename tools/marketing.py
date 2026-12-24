"""ছোট marketing calculator। কিছু install করতে হয় না।

    python3 tools/marketing.py breakeven --price 990 --product 480 ...
    python3 tools/marketing.py --help
"""
import argparse
import math
import re
from statistics import NormalDist
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


def breakeven(price, product, packaging, cod_fee, return_cost, confirm, deliver, profit=0):
    """Break even আর target CPA, প্রতিটা দেওয়া (placed) order এ।"""
    margin = price - product - packaging - cod_fee
    delivered = confirm * deliver
    returned = confirm * (1 - deliver)
    cpa = delivered * margin - returned * return_cost
    return {
        "margin": margin,
        "delivered_rate": delivered,
        "breakeven_cpa": cpa,
        "breakeven_roas": price / cpa if cpa > 0 else math.inf,
        "target_cpa": cpa - profit * delivered,
    }


def month(orders, cpa, confirm, deliver, aov, margin, return_cost, repeat=0, repeat_cost=0, fixed=0):
    """এক মাসের লাভ। margin মানে একটা delivered order এ ads এর আগে যা থাকে।"""
    confirmed = orders * confirm
    delivered = round(confirmed * deliver)
    returned = round(confirmed) - delivered
    ads = orders * cpa
    revenue = (delivered + repeat) * aov
    profit = delivered * margin - returned * return_cost + repeat * (margin - repeat_cost) - ads - fixed
    return {"delivered": delivered, "returned": returned, "revenue": revenue, "ads": ads,
            "mer": revenue / ads if ads else math.inf, "profit": profit}


def sample_size(base, target, confidence=0.95, power=0.80):
    """দুই পাশের A/B test এ প্রতি পাশে কত visitor লাগে।"""
    if not (0 < base < 1 and 0 < target < 1) or base == target:
        raise ValueError("base আর target 0 থেকে 1 এর মধ্যে, আর আলাদা হতে হবে")
    z = NormalDist().inv_cdf(1 - (1 - confidence) / 2) + NormalDist().inv_cdf(power)
    spread = base * (1 - base) + target * (1 - target)
    return math.ceil(z * z * spread / (target - base) ** 2)


def luck(expected, coverage=0.90):
    """আসল গড় expected হলে, শুধু ভাগ্যে order কত থেকে কত হতে পারে (Poisson)।"""
    if not 0 < expected <= 500:
        raise ValueError("expected 0 থেকে 500 এর মধ্যে")
    tail, k, total = (1 - coverage) / 2, 0, 0.0
    chance, low = math.exp(-expected), None
    while True:
        total += chance
        if low is None and total >= tail:
            low = k
        if total >= 1 - tail:
            return low, k
        k += 1
        chance *= expected / k


def ab_test(a_visitors, a_orders, b_visitors, b_orders):
    """দুই পাশের z test। p যত ছোট, পার্থক্যটা ভাগ্য হওয়ার সম্ভাবনা তত কম।"""
    if min(a_visitors, b_visitors) <= 0 or a_orders > a_visitors or b_orders > b_visitors:
        raise ValueError("visitor 0 এর বেশি, আর order visitor এর বেশি হতে পারে না")
    a, b = a_orders / a_visitors, b_orders / b_visitors
    pooled = (a_orders + b_orders) / (a_visitors + b_visitors)
    se = math.sqrt(pooled * (1 - pooled) * (1 / a_visitors + 1 / b_visitors))
    p = 2 * (1 - NormalDist().cdf(abs(b - a) / se)) if se else 1.0
    return {"a_rate": a, "b_rate": b, "lift": b / a - 1 if a else math.inf, "p_value": p}


def utm(url, source, medium, campaign, content=""):
    """ছোট হাতের, underscore দেওয়া UTM link। পুরোনো UTM থাকলে বদলে দেয়।"""
    clean = lambda s: re.sub(r"[^\w]+", "_", s.strip().lower()).strip("_")
    parts = urlsplit(url)
    query = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if not k.startswith("utm_")]
    query += [("utm_source", clean(source)), ("utm_medium", clean(medium)), ("utm_campaign", clean(campaign))]
    if content:
        query.append(("utm_content", clean(content)))
    return urlunsplit(parts._replace(query=urlencode(query)))


def main():
    parser = argparse.ArgumentParser(description="Marketing calculator")
    sub = parser.add_subparsers(dest="cmd", required=True)

    def command(name, help_text, needed, optional=(), kind=float):
        p = sub.add_parser(name, help=help_text)
        for arg in needed:
            p.add_argument(f"--{arg}", type=kind, required=True)
        for arg, default in optional:
            p.add_argument(f"--{arg}", type=kind, default=default)

    command("breakeven", "একটা order আনতে সর্বোচ্চ কত খরচ করা যায়",
            ["price", "product", "packaging", "cod-fee", "return-cost", "confirm", "deliver"], [("profit", 0)])
    command("month", "এক মাসের লাভ",
            ["orders", "cpa", "confirm", "deliver", "aov", "margin", "return-cost"],
            [("repeat", 0), ("repeat-cost", 0), ("fixed", 0)])
    command("samplesize", "A/B test এ কত visitor লাগে", ["base", "target"])
    command("abtest", "A/B test এর ফল", ["a-visitors", "a-orders", "b-visitors", "b-orders"])
    command("luck", "শুধু ভাগ্যে order কত ওঠানামা করে", ["expected"], [("coverage", 0.90)])
    command("utm", "UTM link", ["url", "source", "medium", "campaign"], [("content", "")], kind=str)
    args = vars(parser.parse_args())
    cmd = args.pop("cmd")

    try:
        if cmd == "breakeven":
            r = breakeven(**args)
            print(f"Delivered order এ থাকে : ৳{r['margin']:,.0f}")
            print(f"Break even CPA          : ৳{r['breakeven_cpa']:,.0f}")
            print(f"Break even ROAS         : {r['breakeven_roas']:.2f}")
            print(f"Target CPA              : ৳{r['target_cpa']:,.0f}")
            if r["breakeven_cpa"] <= 0:
                print("সাবধান: ads ছাড়াই লোকসান। দাম, খরচ বা return ঠিক করো।")
        elif cmd == "month":
            r = month(**args)
            print(f"Delivered {r['delivered']:,.0f}, return {r['returned']:,.0f}")
            print(f"বিক্রি ৳{r['revenue']:,.0f} | ads ৳{r['ads']:,.0f} | MER {r['mer']:.2f}")
            print(f"লাভ ৳{r['profit']:,.0f}")
        elif cmd == "samplesize":
            print(f"প্রতি পাশে {sample_size(**args):,} visitor")
        elif cmd == "abtest":
            r = ab_test(**args)
            print(f"A {r['a_rate']:.2%} | B {r['b_rate']:.2%} | পার্থক্য {r['lift']:+.1%} | p = {r['p_value']:.4f}")
            print("পার্থক্যটা সম্ভবত সত্যি।" if r["p_value"] < 0.05 else "এখনও নিশ্চিত না। আগে ঠিক করা size পর্যন্ত চালাও।")
        elif cmd == "luck":
            low, high = luck(**args)
            print(f"গড়ে {args['expected']:g}টা আসার কথা হলে, {args['coverage']:.0%} সময় আসবে {low} থেকে {high}টা")
        else:
            print(utm(**args))
    except ValueError as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
