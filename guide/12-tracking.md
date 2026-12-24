# 12. Tracking: GA4, Tag Manager, Pixel আর Conversions API

> **সময়:** 8 ঘণ্টা · **শেষে পারবে:** একটা অর্ডার কোন ad থেকে এল, সেটা প্রমাণ সহ দেখাতে

Tracking ছাড়া ads মানে চোখ বেঁধে গাড়ি চালানো। আর ভুল tracking আরও খারাপ, কারণ তখন algorithm ভুল মানুষ খোঁজা শেখে। **Ads চালানোর আগে এই module শেষ করো।**

```mermaid
flowchart LR
    accTitle: Browser আর server থেকে event কীভাবে যায়
    A["Customer অর্ডার দিল"] --> B["Browser<br/>Tag Manager"]
    A --> C["তোমার server"]
    B --> D["GA4"]
    B --> E["Meta Pixel"]
    C --> F["Conversions API"]
    E --> G["Meta একই event_id<br/>দেখে একটা গোনে"]
    F --> G
```

## কোনটার কাজ কী

| Tool | কাজ |
|---|---|
| Google Tag Manager | সব tag এক জায়গা থেকে, code না বদলে |
| GA4 | Site এ মানুষ কী করছে, সব channel মিলিয়ে |
| Meta Pixel | Browser থেকে Meta কে জানানো |
| Conversions API (CAPI) | Server থেকে Meta কে জানানো, ad blocker এ আটকায় না |
| Search Console | Google search থেকে কী আসছে |
| Microsoft Clarity | মানুষ কোথায় চাপ দেয়, screen recording, free |

## Event এর তালিকা

| ঘটনা | GA4 | Meta |
|---|---|---|
| Product দেখল | `view_item` | `ViewContent` |
| Cart এ নিল | `add_to_cart` | `AddToCart` |
| Checkout | `begin_checkout` | `InitiateCheckout` |
| অর্ডার | `purchase` | `Purchase` |
| Form দিল | `generate_lead` | `Lead` |

`purchase` এর সাথে value, currency (`BDT`), আর transaction ID পাঠাও। Page refresh করলে যেন দুবার না গোনে, এটা যাচাই করো।

```js
// thank you page
dataLayer.push({
  event: "purchase",
  event_id: "order-10482",
  ecommerce: { transaction_id: "10482", value: 990, currency: "BDT",
    items: [{ item_id: "BOX1", item_name: "Jhokjhoke Box", price: 990, quantity: 1 }] }
});
```

## Pixel আর CAPI একসাথে

দুটোই চালাও, আর দুই জায়গায় **একই event নাম আর একই ID** দাও (Pixel এ `eventID`, server এ `event_id`)। Meta তখন দুটোকে একটা ধরে। ID না মিললে একটা অর্ডার দুটো দেখাবে, আর তুমি ভাববে ad দারুণ চলছে।

```js
fbq("track", "Purchase", { value: 990, currency: "BDT" }, { eventID: "order-10482" });
```

```python
import hashlib

def clean_phone(raw):
    digits = "".join(ch for ch in raw if ch.isdigit()).lstrip("0")
    return digits if digits.startswith("880") else "880" + digits

event = {
    "event_name": "Purchase",
    "event_time": 1798000000,          # unix সময়, সেকেন্ডে
    "event_id": "order-10482",         # Pixel এর সাথে হুবহু এক
    "action_source": "website",
    "event_source_url": "https://example.com/thank-you",
    "user_data": {
        "ph": [hashlib.sha256(clean_phone("01712-345678").encode()).hexdigest()],
        "client_ip_address": "203.0.113.7",
        "client_user_agent": "Mozilla/5.0",
    },
    "custom_data": {"currency": "BDT", "value": 990},
}
```

ফোন আর email SHA256 এ hash করে যায়, IP আর user agent যায় সোজা। Access token server এ রাখো, browser এ কখনো না। Meta এর docs বলছে Event Match Quality 6 বা তার উপরে রাখার চেষ্টা করতে।

**`event_time` 7 দিনের বেশি পুরোনো হলে পুরো request বাতিল হয়।** চালানোর মতো code, queue আর ভুল ধরার উপায়: [নিজের server থেকে CAPI](../advanced/03-capi-server.md)।

## COD এর আসল সমস্যা

অর্ডার মানেই বিক্রি না। Meta "Purchase" দেখে শেখে, কিন্তু 15 ভাগ ফেরত আসে। তিনটা সমাধান, সহজ থেকে কঠিন:

1. রিপোর্টে নিজের sheet থেকে **delivered CPA** হিসাব করো
2. ফোনে confirm হওয়ার পর server থেকে Purchase পাঠাও, যদি সাধারণত একই দিনে confirm হয়
3. Delivered হলে আলাদা custom event (`OrderDelivered`) পাঠাও, volume বাড়লে সেটা দিয়ে optimize করো

মাঝপথে নিয়ম বদলালে আগের সংখ্যার সাথে তুলনা করা যাবে না। তারিখ লিখে রাখো।

## UTM

প্রতিটা link এ লাগাও। সব ছোট হাতের, ফাঁকা জায়গায় underscore:

```text
?utm_source=facebook&utm_medium=paid_social&utm_campaign=box_sales_jan&utm_content=sponge31_hook_a
```

নাম একবার ঠিক করো আর বদলিও না। Tool দিয়ে বানাও:

```bash
python3 tools/marketing.py utm --url https://example.com/box --source facebook \
  --medium paid_social --campaign "Box Sales Jan" --content "Sponge31 Hook A"
```

নিজের site এর ভেতরের link এ UTM দিও না, এতে আসল source মুছে যায়।

## GA4 এ যে 4টা জায়গা দেখবে

1. **Traffic acquisition:** কোথা থেকে আসছে
2. **Landing page:** কোন page কাজ করছে
3. **Funnel exploration:** কোথায় ঝরছে
4. **Advertising → attribution:** কোন channel সাহায্য করছে

`purchase` কে Key event বানাও। Data retention 2 মাসে থাকলে 14 মাস করো। নিজের অফিসের traffic বাদ দাও।

## Privacy

কী জমা করছ privacy policy তে লেখো। দরকারের বেশি নিও না। Europe এর customer থাকলে সম্মতির আগে tag চালানো যাবে না, Consent Mode লাগবে।

## যাচাই

- [ ] Tag Manager এর Preview mode এ প্রতিটা event একবার করে যায়
- [ ] GA4 এর DebugView তে দেখা যায়
- [ ] Meta Events Manager এর Test Events এ browser আর server দুটোই, "deduplicated" লেখা
- [ ] একটা test অর্ডার দিয়ে value ঠিক এসেছে
- [ ] GA4 এর অর্ডার আর নিজের database এর অর্ডার 10 থেকে 15 ভাগের মধ্যে মেলে

## এখন করো

1. GTM, GA4, Pixel বসাও, উপরের 5টা যাচাই শেষ করো।
2. UTM এর নামের নিয়ম লেখো।
3. প্রতিদিনের sheet খোলো: spend, order, confirmed, delivered। [Tracker CSV](../templates/daily-tracker.csv) আছে।

## এগোনোর আগে

- [ ] গত 10টা অর্ডারের source বলতে পারো
- [ ] Refresh করলে দুবার গোনে না
- [ ] Delivered CPA বের করার sheet আছে
