# 16. Google Ads

> **সময়:** 10 ঘণ্টা · **শেষে পারবে:** একটা Search campaign চালাতে, আর বাজে search term কেটে ফেলতে

Meta তে তুমি মানুষকে থামাও। Google এ মানুষ নিজেই খুঁজছে। তাই Google এ volume কম, কিন্তু চাওয়া বেশি।

## কখন Google আগে

- জরুরি service: AC repair, doctor, plumber, visa
- দামি জিনিস, আগে research করে: laptop, flat, course
- B2B software
- তোমার brand এর নাম মানুষ খুঁজছে

নতুন ধরনের product, যেটা কেউ খোঁজে না, তার জন্য Meta আগে।

## Campaign এর ধরন, ডিসেম্বর 2026

| ধরন | কী | কখন |
|---|---|---|
| **Search** | Search ফলে লেখা ad | প্রায় সবার শুরু |
| **AI Max for Search** | আলাদা campaign না, Search এর উপর AI feature: বেশি search ধরা, লেখা বদলানো, landing page বাছা | Conversion tracking ঠিক, আর কিছু data জমলে |
| **Shopping** | ছবি আর দাম সহ product | E-commerce, Merchant Center লাগে |
| **Performance Max** | Google এর সব জায়গা একসাথে | মাসে 30+ conversion হলে |
| **Demand Gen** | YouTube, Shorts, Discover, Gmail | Meta এর মতো visual ad |
| **Video, App** | YouTube, app install | দরকার মতো |

**Shopping নিয়ে সাবধান:** Merchant Center এর দেশের তালিকায় বাংলাদেশ নেই (ডিসেম্বর 2026)। বিকল্প আর PMax এর বিস্তারিত: [Shopping আর PMax, গভীরে](../advanced/07-google-shopping-pmax.md)।

Dynamic Search Ads উঠে যাচ্ছে, AI Max এ বদলে দেওয়ার কথা ফেব্রুয়ারি 2027 থেকে। নতুন করে DSA শিখো না।

## Account setup

1. **Expert mode** এ খোলো, "Smart campaign" এর সহজ পথে যেও না
2. Conversion বানাও (purchase, call, lead)। শুধু আসলটা **Primary**, বাকিগুলো Secondary
3. GA4 আর Search Console link করো
4. **Enhanced conversions** চালু
5. Auto apply recommendations **বন্ধ** করো

## Keyword match type

| ধরন | লেখো | কী ধরে |
|---|---|---|
| Broad | `ac repair` | কাছাকাছি অর্থের অনেক কিছু |
| Phrase | `"ac repair"` | এই অর্থটা যে search এ আছে |
| Exact | `[ac repair dhaka]` | একই অর্থ বা উদ্দেশ্য |

ছোট budget এ **exact আর phrase** দিয়ে শুরু। Broad শুধু Smart Bidding আর ভালো conversion data সহ।

## Negative keyword

এটাই তোমার সবচেয়ে বড় সঞ্চয়। প্রথম দিনেই দাও: `free`, `job`, `chakri`, `salary`, `course`, `pdf`, `second hand`, `kivabe`।

**মনে রেখো:** negative সাধারণ keyword এর মতো কাছাকাছি অর্থ ধরে না। `job` দিলে `jobs` আটকায় না। একবচন, বহুবচন, Bangla আর Banglish আলাদা করে দাও।

## Structure

একটা campaign, একটা বিষয়। একটা ad group, একটা intent:

```text
Campaign: AC Service Dhaka
  Ad group: AC repair    → [ac repair dhaka], "ac repair near me", "এসি মেরামত"
  Ad group: AC cleaning  → "ac cleaning service", [ac wash price dhaka]
```

প্রতিটা ad group এর নিজের landing page।

## Responsive Search Ad

15টা headline আর 4টা description দেওয়া যায়, Google মিলিয়ে দেখায়। দাও:
- 3টায় keyword
- 3টায় লাভ
- 3টায় প্রমাণ বা সংখ্যা
- 2টায় দাম বা offer
- 2টায় CTA

একই কথা ঘুরিয়ে লিখো না। Sitelink, callout, call আর location asset সব ভরো, এতে ad বড় দেখায়।

## Bidding এর সিঁড়ি

1. **শুরু, data নেই:** Maximize clicks, max CPC সীমা দিয়ে, অথবা tracking ঠিক থাকলে সরাসরি Maximize conversions
2. **মাসে 15 থেকে 30 conversion:** Maximize conversions
3. **30 এর বেশি, স্থির:** Target CPA, গত 30 দিনের আসল CPA থেকে শুরু
4. **দাম নানা রকম:** Target ROAS

Target হঠাৎ অনেক কমিও না, traffic শুকিয়ে যাবে। 10 থেকে 15 ভাগ করে নামাও। সংখ্যাগুলো অভিজ্ঞতার, Google এর কড়া নিয়ম না।

## Search terms report: সপ্তাহের আসল কাজ

প্রতি সপ্তাহে দেখো মানুষ আসলে কী লিখেছিল:
- অপ্রাসঙ্গিক → negative
- ভালো, নিজের keyword না → exact হিসেবে যোগ
- অনেক click, 0 order → page দেখো, না হলে negative

## Quality Score

তিনটা জিনিস: click আসার সম্ভাবনা, ad এর সাথে search এর মিল, landing page। কম হলে একই জায়গার জন্য বেশি টাকা দিতে হয়। লক্ষ্য হিসেবে না, **রোগ ধরার যন্ত্র** হিসেবে ব্যবহার করো।

## Default ফাঁদ

- [ ] Display Network এর টিক তুলে দাও, Search campaign এ
- [ ] Location: "Presence" বাছো, "Presence or interest" না
- [ ] Brand search আলাদা campaign এ, না হলে বাকি সব ভালো দেখাবে
- [ ] Final URL expansion চালু থাকলে blog, career, policy page বাদ দাও

## Performance Max, সাবধানে

- আলাদা product দলের আলাদা asset group
- Search theme, negative keyword আর brand exclusion ব্যবহার করো। Negative শুধু Search আর Shopping অংশে কাজ করে, YouTube বা Display এ না
- নিজের video দাও, না দিলে Google নিজে একটা বাজে বানিয়ে নিতে পারে
- **কোন channel এ টাকা যাচ্ছে** report দেখো
- পুরোনো customer বাদ দিয়ে দেখো নতুন কত আসছে

PMax সুন্দর ROAS দেখায় কারণ brand search আর পুরোনো visitor ধরে। এগুলো বাদ দিয়ে বিচার করো।

## এখন করো

1. 10টা exact বা phrase keyword, 2টা ad group, 20টা negative দিয়ে Search campaign চালাও।
2. 7 দিন পর search terms থেকে অন্তত 10টা negative যোগ করো।
3. 30 দিন পর Meta আর Google এর delivered CPA তুলনা করো।

## এগোনোর আগে

- [ ] তিন match type উদাহরণ সহ বোঝাতে পারো
- [ ] Negative list 40+ শব্দের
- [ ] শুধু আসল conversion টা Primary
