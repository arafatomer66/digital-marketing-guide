# গভীরে 7: Google Shopping আর Performance Max

> **সময়:** 6 ঘণ্টা · **শেষে পারবে:** বাংলাদেশে কোনটা চলবে বুঝতে, feed সাজাতে, আর PMax এর সুন্দর report এ না ঠকতে

[Module 16](../guide/16-google-ads.md) এর Search campaign আগে লাভে আনো। না হলে এই পাতা তোলা থাক।

## বাংলাদেশে Shopping ads

Google এর Merchant Center এর [দেশের তালিকায়](https://support.google.com/merchants/answer/160637) **বাংলাদেশ নেই** (ডিসেম্বর 2026 এ দেখা)। মানে বাংলাদেশের customer কে product এর ছবি আর দাম সহ Shopping ad দেখানোর পথটা official ভাবে নেই। তালিকা বদলায়, তাই মাঝে মাঝে দেখো।

তাহলে কী করবে:

| তুমি | পথ |
|---|---|
| বাংলাদেশে বিক্রি | Search campaign, ভালো category page, organic product schema |
| বিদেশে বিক্রি, তালিকার দেশে | Merchant Center, নিচের feed অংশ |
| Lead বা service | Search, পরে feed ছাড়া PMax |

## Feed: বিদেশে বিক্রি করলে

Shopping এ keyword দেওয়া যায় না। Google তোমার **title পড়ে** ঠিক করে কোন search এ দেখাবে।

- দুর্বল: `Bag 204`
- ভালো: `Jute Tote Bag with Zip, Natural, 38 x 42 cm`

ক্রম: জিনিসটা কী → মূল গুণ → রং → মাপ। যে শব্দে মানুষ খোঁজে সেটা আগে।

যাচাই:
- [ ] দাম আর stock feed, page আর schema তিন জায়গায় হুবহু এক
- [ ] ছবিতে লেখা বা watermark নেই
- [ ] Shipping খরচ আর ফেরতের নিয়ম site এ খোলা
- [ ] Barcode (GTIN) থাকলে দেওয়া, না থাকলে বানিয়ে দেওয়া না
- [ ] Custom label এ margin: high, mid, low। এতে লাভের জিনিসে বেশি টাকা দেওয়া যায়।

## Performance Max কখন

- [ ] Search campaign লাভে আছে
- [ ] মাসে 30 এর মতো conversion, আর সেগুলো আসল বিক্রি (এটা অভিজ্ঞতার সীমা, Google এর নিয়ম না)
- [ ] নিজের ছবি আর অন্তত একটা video আছে
- [ ] Brand search আলাদা campaign এ

একটাও না মিললে অপেক্ষা করো।

## সাজানো

**Asset group = একটা বিষয়।** Mop আর laundry bag এক দলে না। প্রতিটা দলের নিজের লেখা, ছবি, landing page।

**Search theme:** Google এর 2023 এর ঘোষণা অনুযায়ী প্রতি asset group এ 25টা পর্যন্ত। তোমার Search campaign এ যেগুলো বিক্রি এনেছে সেগুলো দাও।

**Negative keyword:** দেওয়া যায়, কিন্তু শুধু **Search আর Shopping** অংশে কাজ করে। YouTube, Display, Discover এ না। তাই negative দিয়ে সব আটকানো গেছে ভেবো না।

**Final URL expansion:** চালু থাকলে blog, career, policy page বাদ দাও।

## PMax এর report এ ঠকার তিনটা জায়গা

1. **Brand search।** যে তোমার নাম লিখে খুঁজছে, সে এমনিতেই আসত। Brand exclusion দিয়ে দেখো ROAS কত থাকে।
2. **পুরোনো customer।** নতুন customer আলাদা করে গোনো।
3. **Search campaign এর order টেনে নেওয়া।** PMax চালুর পর Search কমলে, আর যোগফল একই থাকলে, নতুন কিছু হয়নি।

উদাহরণ:

| সপ্তাহে | আগে | PMax সহ |
|---|---|---|
| Search order | 40 | 26 |
| PMax order | 0 | 22 |
| **মোট** | **40** | **48** |
| খরচ | ৳12,000 | ৳18,000 |

PMax এর নিজের হিসাবে ৳6,000 এ 22 order, CPA ৳273। কিন্তু মোট বেড়েছে মাত্র 8টা, মানে আসলে **৳750 করে**। (Search এর খরচ এখানে একই ধরা।)

## Responsive Search Ad এর মাপ

| অংশ | কতটা | কত অক্ষর |
|---|---|---|
| Headline | কমপক্ষে 3, সর্বোচ্চ 15 | 30 |
| Description | কমপক্ষে 2, সর্বোচ্চ 4 | 90 |
| Path | 2 | 15 করে |

Bangla তে কার আর যুক্তাক্ষর আলাদা করে গোনা হতে পারে, তাই চোখে ছোট দেখালেও ঘর ভরে যায়। লেখার সময় পাশের counter দেখো।

## Script আর experiment

- **Experiment** দিয়ে campaign এর অর্ধেক traffic এ নতুন bidding test করো, পুরোটায় না
- সপ্তাহে একটা automatic report: 0 order এর search term, খরচ অনুযায়ী সাজানো
- Budget হঠাৎ 2 গুণ খরচ হলে নিজেকে email, এমন rule বানাও

## এখন করো

1. উপরের table এ নিজের সংখ্যা বসাও। PMax না চালালে, retargeting দিয়ে একই হিসাব করো।
2. Search campaign এর সেরা 10টা search term লিখে রাখো।
3. বিদেশে বিক্রির ইচ্ছা থাকলে 5টা product এর title নতুন করে লেখো।

## এগোনোর আগে

- [ ] বলতে পারো কেন PMax এর নিজের CPA বিশ্বাস করা যায় না
- [ ] Brand আর brand ছাড়া আলাদা করে দেখো
