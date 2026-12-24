# গভীরে 3: নিজের server থেকে Conversions API

> **সময়:** 5 ঘণ্টা · **শেষে পারবে:** confirm হওয়া order server থেকে Meta তে পাঠাতে, আর ভুল হলে ধরতে

এটা যারা code পারো তাদের জন্য। Shopify বা WooCommerce হলে আগে ওদের তৈরি plugin দেখো। ভিত্তি: [module 12](../guide/12-tracking.md)।

## পুরো ছবি

```mermaid
flowchart LR
    accTitle: Order থেকে Meta পর্যন্ত, queue সহ
    A["Order এল"] --> B["Database এ রাখো<br/>fbp, fbc, IP, agent সহ"]
    B --> C["ফোনে confirm"]
    C --> D["Queue"]
    D --> E["Meta তে পাঠাও"]
    E -->|"ব্যর্থ"| D
```

**Order নেওয়ার request এর ভেতরে Meta কে ডেকো না।** Meta slow হলে তোমার checkout ও slow হবে। Queue বা cron দিয়ে পাঠাও।

## Order এর সাথে কী কী জমা রাখবে

Confirm হয় পরে, তখন browser আর সামনে নেই। তাই order এর সময়ই রাখো:

| কী | কোথা থেকে | Hash? |
|---|---|---|
| Phone, email | Form | হ্যাঁ, SHA256 |
| `_fbp`, `_fbc` cookie | Browser | **না** |
| IP, user agent | Request | **না** |
| Page এর URL | Request | না |
| `event_id` | নিজে বানাও, যেমন `order-10482` | না |

Phone hash এর আগে: চিহ্ন আর সামনের শূন্য বাদ, country code সহ। `01712-345678` হয় `8801712345678`। Email এ ফাঁকা জায়গা বাদ, ছোট হাতের।

## Code

Repo তে [tools/capi.py](../tools/capi.py) আছে, কিছু install লাগে না। আগে না পাঠিয়ে দেখো কী যাবে:

```bash
python3 tools/capi.py --order 10482 --value 990 --phone 01712-345678 \
  --ip 203.0.113.7 --agent "Mozilla/5.0" --url https://example.com/thank-you
```

ঠিক থাকলে Events Manager এর Test Events থেকে code নিয়ে পাঠাও:

```bash
export META_PIXEL_ID=...
export META_TOKEN=...
python3 tools/capi.py --order 10482 --value 990 --phone 01712-345678 \
  --ip 203.0.113.7 --agent "Mozilla/5.0" --url https://example.com/thank-you \
  --test-code TEST12345 --send
```

Token কখনো git এ, browser এ বা screenshot এ না। আসল event পাঠানোর সময় `--test-code` বাদ দাও।

## যে নিয়মগুলো ভাঙলে চুপচাপ ক্ষতি হয়

1. **7 দিন।** Website event এর `event_time` 7 দিনের বেশি পুরোনো হলে Meta error দেয়, আর **পুরো request টাই বাতিল**, শুধু ওই একটা event না। তাই পুরোনো event আলাদা করে বাদ দাও।
2. **সর্বোচ্চ 1,000 event** এক request এ।
3. **একই `event_name` আর একই `event_id`** Pixel আর server এ। না মিললে দুবার গোনে।
4. **Version পুরোনো হয়।** একটা Graph API version অন্তত দুই বছর চলে, তারপর বন্ধ। Calendar এ লিখে রাখো।

## COD তে কোন event কখন

| ঘটনা | Event | কে পাঠায় |
|---|---|---|
| Order দিল | `InitiateCheckout` বা নিজের `OrderPlaced` | Pixel |
| ফোনে confirm | `Purchase` | শুধু server |
| হাতে পৌঁছাল | নিজের `OrderDelivered` | শুধু server |

Confirm এ Purchase পাঠালে thank you page এর Pixel থেকে Purchase **তুলে দাও**, না হলে দুটো আলাদা সময়ে দুবার যাবে।

`OrderDelivered` এর `event_time` এ **delivery এর সময়** দাও, order এর না। ঢাকার বাইরের order পৌঁছাতে দেরি হলে order এর সময় দিয়ে 7 দিন পার হয়ে যেতে পারে।

তিনটা একসাথে বদলিও না। আগে Purchase confirm এ নাও, দুই সপ্তাহ দেখো।

## ব্যর্থ হলে

- Network সমস্যা বা 5xx: আবার চেষ্টা, 1 মিনিট, 5 মিনিট, 30 মিনিট পর। একই `event_id` থাকলে দুবার গোনার ভয় কম।
- 4xx: আবার পাঠিয়ে লাভ নেই, data বা token ভুল। Log এ লেখো, নিজেকে alert দাও।
- Log এ ফোন নম্বর লিখো না, order ID যথেষ্ট।

## প্রতিদিনের যাচাই

Database এ আজকের confirmed order আর Events Manager এর server Purchase পাশাপাশি রাখো। **5 ভাগের বেশি ফারাক হলে সেদিনই খোঁজো।** এই সীমাটা আমার পরামর্শ, Meta এর নিয়ম না।

## এখন করো

1. `capi.py` না পাঠিয়ে চালাও, আর দেখো ফোনটা hash হয়েছে, IP হয়নি।
2. Test code দিয়ে একটা event পাঠাও, Test Events এ দেখো।
3. Order table এ উপরের পাঁচটা জিনিস রাখার জায়গা বানাও।

## এগোনোর আগে

- [ ] Test Events এ server event দেখা গেছে
- [ ] Token শুধু server এর environment এ
- [ ] 7 দিনের পুরোনো event আলাদা করার code আছে
- [ ] Customer কে privacy policy তে জানানো আছে
