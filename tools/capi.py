"""Server থেকে Meta Conversions API তে একটা Purchase পাঠানো। কিছু install করতে হয় না।

--send না দিলে কিছুই পাঠায় না, শুধু দেখায় কী যেত।
Token আর pixel ID আসে META_TOKEN আর META_PIXEL_ID environment থেকে।
"""
import argparse
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request

VERSION = "v27.0"            # পাঠানোর আগে Meta এর docs এ এখনকার version দেখে নাও
WEEK = 7 * 24 * 3600         # এর চেয়ে পুরোনো একটা event পুরো request বাতিল করে


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def clean_phone(raw, country="880"):
    """01712-345678, +880 1712 345678 আর 1712345678, তিনটাই 8801712345678 হয়।"""
    digits = "".join(c for c in raw if c in "0123456789").lstrip("0")
    if not digits:
        raise ValueError("ফোন নম্বরে কোনো সংখ্যা নেই")
    return digits if digits.startswith(country) else country + digits


def purchase(order, value, phone, ip, agent, url, when=None, email="", fbp="", fbc="",
             currency="BDT", name="Purchase", now=None):
    now = int(now or time.time())
    when = int(when or now)
    if when > now or now - when > WEEK:
        raise ValueError("event_time গত 7 দিনের মধ্যে হতে হবে")
    user = {"ph": [sha(clean_phone(phone))], "client_ip_address": ip, "client_user_agent": agent}
    if email.strip():
        user["em"] = [sha(email.strip().lower())]
    if fbp:
        user["fbp"] = fbp    # fbp, fbc, IP আর user agent hash হয় না
    if fbc:
        user["fbc"] = fbc
    return {"event_name": name, "event_time": when, "event_id": f"order-{order}",
            "action_source": "website", "event_source_url": url, "user_data": user,
            "custom_data": {"currency": currency, "value": value, "order_id": str(order)}}


def body(events, test_code=""):
    if not 1 <= len(events) <= 1000:
        raise ValueError("এক request এ 1 থেকে 1,000 event")
    out = {"data": events}
    if test_code:
        out["test_event_code"] = test_code
    return out


def send(payload, pixel, token):
    req = urllib.request.Request(
        f"https://graph.facebook.com/{VERSION}/{pixel}/events",
        data=json.dumps({**payload, "access_token": token}).encode(),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.load(r)


def main():
    p = argparse.ArgumentParser(description="Meta Conversions API তে একটা Purchase")
    for name in ("order", "phone", "ip", "agent", "url"):
        p.add_argument(f"--{name}", required=True)
    p.add_argument("--value", type=float, required=True)
    for name in ("email", "fbp", "fbc", "test-code"):
        p.add_argument(f"--{name}", default="")
    p.add_argument("--send", action="store_true", help="সত্যি পাঠাও")
    a = p.parse_args()
    payload = body([purchase(a.order, a.value, a.phone, a.ip, a.agent, a.url,
                             email=a.email, fbp=a.fbp, fbc=a.fbc)], a.test_code)
    if not a.send:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        print("পাঠানো হয়নি। পাঠাতে --send দাও।", file=sys.stderr)
        return
    pixel, token = os.environ.get("META_PIXEL_ID"), os.environ.get("META_TOKEN")
    if not pixel or not token:
        sys.exit("META_PIXEL_ID আর META_TOKEN environment এ বসাও")
    try:
        print(send(payload, pixel, token))
    except urllib.error.HTTPError as e:
        sys.exit(f"Meta নেয়নি ({e.code}): {e.read().decode()}")
    except urllib.error.URLError as e:
        sys.exit(f"Network সমস্যা, পরে আবার চেষ্টা করো: {e.reason}")


if __name__ == "__main__":
    main()
