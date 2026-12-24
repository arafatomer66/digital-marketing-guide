# 14. Meta ads: শূন্য থেকে প্রথম campaign

> **সময়:** 8 ঘণ্টা · **শেষে পারবে:** Facebook আর Instagram এ নিজের হাতে একটা sales campaign চালু করতে

ডিসেম্বর 2026 এর অবস্থা ধরে লেখা। Meta প্রতি মাসে button সরায়, তাই নাম একটু আলাদা দেখলে ঘাবড়িও না, যুক্তিটা একই থাকে।

## ধাপ 1: ভিত ঠিক করা

1. [business.facebook.com](https://business.facebook.com) এ Business portfolio, নিজের আসল নামে
2. Page, Instagram, WhatsApp যোগ করো
3. নতুন ad account: currency আর timezone (Asia/Dhaka) ভেবে দাও, পরে বদলানো ঝামেলা
4. Pixel (dataset) বানাও, site এ বসাও, [module 12](12-tracking.md) এর যাচাই শেষ করো
5. Domain verify করো
6. **Two factor authentication** সবার জন্য, আর অন্তত দুজন admin
7. Payment method দাও, account spending limit বসাও

কাউকে কাজ দিলে নিজের password না, Business portfolio থেকে **partner access** দাও।

## Boost না Ads Manager?

Boost দিয়ে like আর message আসে, নিয়ন্ত্রণ কম। বিক্রির জন্য সবসময় **Ads Manager**।

কোথাও আটকালে সংখ্যা পড়ার অনুশীলন: [10টা report](../advanced/02-onushilon.md)।

## ধাপ 2: Objective

| লক্ষ্য | Objective | Optimize |
|---|---|---|
| Website এ অর্ডার | Sales | Purchase |
| WhatsApp বা Messenger এ অর্ডার | Sales বা Engagement | Conversation |
| Form এ তথ্য | Leads | Lead |
| App | App promotion | Install বা purchase |
| শুধু পরিচিতি | Awareness | Reach |

**তুমি যা চাও, সেটাই বেছে নাও।** Traffic চাইলে Meta click করা মানুষ আনবে, ক্রেতা না। বিক্রির আগে "আগে একটু traffic দিই" নতুনদের সবচেয়ে দামি ভুল।

## ধাপ 3: Campaign

- নাম: `SALES | Box | BD | 2026-01`
- **Advantage+ campaign budget:** ad set একটা হলে পার্থক্য নেই। একাধিক হলে Meta কে ভাগ করতে দেয়।
- Bid strategy: শুরুতে **Highest volume**। Cost cap পরে।

এখন আলাদা "Advantage+ Shopping" বলে কিছু বানাতে হয় না। Budget, audience আর placement তিনটাই automatic রাখলে campaign টা Advantage+ হিসেবে চলে।

## ধাপ 4: Ad set

**Conversion location:** Website (বা message app)
**Event:** Purchase
**Attribution:** default দিয়ে শুরু করো, তুলনার সময় একই রাখো

**Audience:** বেশিরভাগের জন্য এখন **broad** ভালো চলে:
- এলাকা: যেখানে সত্যি delivery দাও। Dhaka দিয়ে শুরু করলে return কম হয়।
- বয়স: সত্যি সীমা থাকলে তবেই
- Interest: দিলে সেটা Advantage+ এ পরামর্শ হিসেবে কাজ করে, দেয়াল না

Audience খোঁজার কাজ এখন creative করে। "দুজনেই চাকরি করেন?" দিয়ে শুরু হওয়া ad নিজেই ঠিক মানুষ টেনে আনে।

**বাদ দাও (exclude):** গত 30 দিনের ক্রেতা, যদি তারা এত তাড়াতাড়ি আবার না কেনে।

**Placement:** Advantage+ placements। 2026 এর শেষ দিকে Sales আর Lead campaign এ হাতে placement বাছা ধাপে ধাপে উঠে যাচ্ছে বলে খবর আছে, তাই তোমার account এ option টা নাও থাকতে পারে। তখন account settings এর placement control দেখো।

**Budget:** [module 13](13-ads-basics.md) এর হিসাব মতো।

## ধাপ 5: Ad

- 3 থেকে 5টা **সত্যিকারের আলাদা** creative ([module 08](08-video-creative.md))
- Primary text এর প্রথম লাইন hook, কারণ বাকিটা "See more" এর নিচে
- Headline: offer। "পুরো মাসের বক্স ৳990"
- CTA: Order বা Shop now
- URL parameter এ UTM
- **Advantage+ creative এর প্রতিটা option খুলে দেখো।** কিছু option নিজে থেকে ছবি বা লেখা বদলাতে পারে। যেটাতে product বা দাবি ভুল দেখাবে, বন্ধ করো।
- Preview তে সব placement দেখো

## ধাপ 6: Publish এর আগে

- [ ] Link মোবাইলে খোলে
- [ ] দাম ad আর page এ এক
- [ ] Pixel এর Purchase event সবুজ
- [ ] Budget daily নাকি lifetime, ঠিক দেখেছ (একটা শূন্য বেশি হয়নি)
- [ ] Inbox এ উত্তর দেওয়ার মানুষ আছে

পুরো তালিকা: [campaign brief](../templates/campaign-brief.md)।

টাকা দেওয়ার আগে [পুরো মহড়াটা](../advanced/09-meta-hate-kolome.md) একবার করো।

## প্রথম 7 দিন

| দিন | কাজ |
|---|---|
| 1 | চলছে কিনা, tracking আসছে কিনা। আর কিছু না। |
| 2 থেকে 3 | হাত দিও না। Comment এর উত্তর দাও। |
| 4 | কোনো ad target CPA এর 2 গুণ খরচ করে একটাও order না আনলে বন্ধ করো |
| 7 | [Test log](../templates/ad-test-log.csv) এ লেখো কী শিখলে, পরের 3টা creative ঠিক করো |

বারবার budget, audience বা creative বদলালে learning আবার শুরু হতে পারে। তাই বদলাও গুছিয়ে, সপ্তাহে এক বা দুবার।

## Message campaign চালালে

- Welcome message এ 3টা button: দাম, কী কী আছে, অর্ডার
- 5 মিনিটের মধ্যে উত্তর। দেরি হলে মানুষ অন্য page এ চলে যায়। নিজের inbox এ মেপে দেখো: 5 মিনিটে উত্তর পাওয়া আর 1 ঘণ্টায় পাওয়া মানুষের order এর হার।
- প্রতিটা অর্ডার কোন ad থেকে এল label দাও
- খরচ ÷ **অর্ডার** মাপো, message এর দাম না

## Ad reject বা account বন্ধ হলে

সাধারণ কারণ: "আপনি কি মোটা?" ধরনের ব্যক্তিগত কথা, আগে আর পরের শরীরের ছবি, অবাস্তব দাবি, রোগ সারানোর কথা, অন্যের brand, page এর সাথে ad না মেলা। আগে [Advertising Standards](https://transparency.meta.com/policies/ad-standards/) পড়ে ঠিক করো, তারপর **Request review**। একই ad বারবার জমা দিও না, আর নতুন account খুলে পাশ কাটাতে যেও না, ওটাতেই স্থায়ী ban হয়।

## এখন করো

1. ধাপ 1 পুরো শেষ করো।
2. একটা campaign, একটা ad set, 3টা আলাদা ad চালাও।
3. 7 দিন পর diagnosis table মিলিয়ে এক পাতার report লেখো।

## এগোনোর আগে

- [ ] নিজের হাতে campaign চালু করেছ
- [ ] Ads Manager এর order আর নিজের sheet মিলিয়েছ
- [ ] জানো কোন সংখ্যাটা আগে ঠিক করতে হবে
