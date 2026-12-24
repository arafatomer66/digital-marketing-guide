# 13. Paid ads এর মূল কথা

> **সময়:** 4 ঘণ্টা · **শেষে পারবে:** যেকোনো ad report এর সংখ্যা পড়ে সমস্যা কোথায় বলতে, আর budget ঠিক করতে

## Auction কীভাবে চলে

প্রতিবার কেউ scroll করে, তার সামনে জায়গাটার জন্য নিলাম হয়। কিন্তু সবচেয়ে বেশি টাকা দিলেই জেতে না। Meta মোটামুটি এভাবে দেখে:

**মোট মূল্য = bid × কাজটা করার সম্ভাবনা + ad এর মান**

মানে ভালো ad কম দামে জায়গা পায়। **Creative ই তোমার সবচেয়ে বড় bid।**

## সংখ্যার ভাষা

| সংখ্যা | হিসাব | কী বোঝায় |
|---|---|---|
| CPM | খরচ ÷ impression × 1000 | জায়গার দাম |
| CTR | click ÷ impression | Ad টা টানছে কিনা |
| CPC | খরচ ÷ click | একজন আনার দাম |
| CVR | order ÷ click | Page আর offer |
| CPA | খরচ ÷ order | একটা অর্ডারের দাম |
| ROAS | বিক্রি ÷ খরচ | টাকায় কত ফেরে |
| Frequency | impression ÷ মানুষ | একজন কতবার দেখল |
| Hook rate | 3 সেকেন্ড view ÷ impression | শুরুটা থামায় কিনা |
| MER | মোট বিক্রি ÷ মোট ads খরচ | পুরো ব্যবসার স্বাস্থ্য |

সব মিলে: **CPA = CPM ÷ (1000 × CTR × CVR)**। CPA বাড়লে এই তিনটার কোনটা নড়ল দেখো।

উদাহরণ: খরচ ৳30,000, impression 400,000, click 6,000, order 120। CPM ৳75, CTR 1.5%, CPC ৳5, CVR 2%, CPA ৳250।

## Diagnosis table

| লক্ষণ | সম্ভাব্য কারণ | কী করবে |
|---|---|---|
| CPM বেশি, CTR কম | Ad বিরক্তিকর, audience খুব ছোট | নতুন creative, audience বড় করো |
| CTR ভালো, CVR কম | Page slow, দাম চমক, message মেলে না | Page ঠিক করো, ad বন্ধ কোরো না |
| CTR কম, CVR ভালো | Offer ভালো, hook দুর্বল | নতুন hook |
| আগে ভালো, এখন খারাপ, frequency বাড়ছে | একই মানুষ বারবার দেখছে | নতুন angle |
| Click অনেক, page view কম | Page load হচ্ছে না, ভুল click | Speed, placement দেখো |
| Order ভালো, delivered কম | ভুল মানুষ বা দুর্বল confirm | ফোন, ad এর দাবি যাচাই |
| হঠাৎ সব শূন্য | Tracking ভেঙেছে, payment আটকেছে | আগে এটাই দেখো |

হাত পাকাতে: [10টা report, উত্তর সহ](../advanced/02-onushilon.md)।

## Budget ঠিক করা

Algorithm শিখতে data লাগে। Meta তে প্রচলিত নিয়ম: একটা ad set সপ্তাহে প্রায় **50টা** optimization event পেলে learning phase থেকে বের হয়। সংখ্যাটা marketing blog এ সবাই লেখে, কিন্তু Meta এর নিজের page এ মিলিয়ে দেখা যায়নি। তাই Ads Manager এর Delivery ঘরে যা দেখায় সেটাই ধরো।

Target CPA ৳263 হলে: 50 × 263 ÷ 7 = **দিনে প্রায় ৳1,880**, একটা ad set এ।

এত না থাকলে:
- একটাই campaign, একটাই ad set, ভাগ কোরো না
- দরকার হলে আরও ঘন ঘন হয় এমন event এ optimize করো, যেমন InitiateCheckout। তবে সস্তা event মানে দুর্বল মানুষ আসতে পারে।
- দিনে ৳500 দিয়েও শেখা যায়, শুধু সময় বেশি লাগবে আর সংখ্যা বেশি লাফাবে

**Test এর টাকা = ফি, investment না।** যেটা হারালে ঘুম হবে না, সেটা দিও না।

## বাংলাদেশ থেকে payment

- **Meta:** international card (dual currency), আর সেপ্টেম্বর 2026 এ [Financial Express জানিয়েছে](https://thefinancialexpress.com.bd/trade/small-businesses-in-bangladesh-can-now-pay-for-meta-ads-with-bkash) এখন **bKash** দিয়েও Meta ads এর টাকা দেওয়া যায়
- **Google:** international card
- **TikTok:** সরাসরি account খোলার তালিকায় বাংলাদেশ নেই বলে একটা payment কোম্পানি লিখেছে, তাই অনেকে অনুমোদিত agency দিয়ে চালায়। শুরু করার আগে TikTok এর নিজের তালিকা দেখো।
- Card এ passport endorsement লাগে, আর সীমা ব্যাংকভেদে আলাদা। ব্যাংকে জিজ্ঞেস করো।
- **VAT:** 15% এর হিসাব রাখো। BIN থাকলে ad account এ যোগ করো, তারপর কী হয় তা accountant এর কাছে জেনে নাও।

VAT লাগলে সেটা CPA এর অংশ। Ads Manager ৳250 দেখালে 15% VAT সহ আসলে **৳287.5**।

অচেনা "ডলার বিক্রেতা" বা ভাড়া করা ad account দিয়ে শুরু কোরো না। Account বন্ধ হলে page, pixel আর টাকা সব যেতে পারে।

## Campaign structure এর তিন স্তর

- **Campaign:** লক্ষ্য কী (বিক্রি, lead, message)
- **Ad set বা ad group:** কাকে, কোথায়, কত টাকা
- **Ad:** কী দেখবে

## এখন করো

1. উপরের CPA এর সূত্রে নিজের লক্ষ্য বসাও। CVR 2% ধরলে কোন CPC পর্যন্ত চলবে?
2. প্রথম মাসের test budget লেখো, আর কোন সংখ্যায় থামবে।
3. Payment method আর VAT এর ব্যাপারটা পরিষ্কার করো।

## এগোনোর আগে

- [ ] CPA বাড়লে কোন তিনটা সংখ্যা দেখবে জানো
- [ ] Payment চালু
- [ ] Module 02 এর target CPA হাতে আছে, VAT ধরে
