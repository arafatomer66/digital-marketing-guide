# গভীরে 2: 10টা report, তুমি ডাক্তার

> **সময়:** 3 ঘণ্টা · **শেষে পারবে:** report হাতে পেলে 5 মিনিটে বলতে সমস্যা কোথায় আর কাল কী করবে

Report পড়া শেখা যায় শুধু report পড়ে। আগে কাগজে নিজের উত্তর লেখো, তারপর খোলো। সংখ্যা বানানো, হিসাব যাচাই করা (`python3 tools/test_marketing.py`)।

## 1. Order আসছে, কিন্তু দামি

খরচ ৳12,000, impression 100,000, click 800, order 40। Break even CPA ৳250।

<details markdown="1"><summary>উত্তর</summary>

CPM ৳120, CTR 0.8%, CVR 5%, CPA **৳300**। Page দারুণ, ad টানছে না। **Page এ হাত দিও না, নতুন hook দাও।** CTR 1.6% হলে আর বাকি সব একই থাকলে CPA হবে ৳150।

</details>

## 2. Click সস্তা, order নেই

খরচ ৳10,000, impression 125,000, click 2,500, page view 1,100, order 20।

<details markdown="1"><summary>উত্তর</summary>

CTR 2%, CPC ৳4, সুন্দর। কিন্তু click এর মাত্র **44 ভাগ** page দেখেছে। CPA ৳500। আগে নিজের ফোনে mobile data দিয়ে page খোলো: slow, নাকি link ভাঙা, নাকি tracking দেরিতে চালু হয়। Ad বদলালে এই সমস্যা যাবে না।

</details>

## 3. লাভ, নাকি লোকসান?

দাম ৳650, product ৳300, packaging ৳20, COD fee ৳10, একটা return এ ক্ষতি ৳130। Confirm 85%, delivery 80%। Ads Manager বলছে CPA ৳180। VAT 15% লাগে।

<details markdown="1"><summary>উত্তর</summary>

Margin ৳320। Break even CPA = 0.68 × 320 − 0.17 × 130 = **৳195.5**। VAT সহ আসল CPA ৳207। প্রতি order এ **৳11.5 লোকসান**, যদিও dashboard এ সব সবুজ।

</details>

## 4. Budget বাড়ানো ঠিক হলো?

দিনে ৳3,000 তে 12 order। এখন ৳4,500 তে 16 order। Break even ৳339।

<details markdown="1"><summary>উত্তর</summary>

গড় CPA ৳281, ভালো দেখায়। কিন্তু বাড়তি ৳1,500 এ এসেছে 4টা, মানে **৳375 করে**। বাড়তি টাকাটা লোকসান করছে। নতুন angle না আসা পর্যন্ত ৳3,000 এ ফেরো।

</details>

## 5. কোন ad জিতল?

A: ৳600 খরচ, 3 order। B: ৳1,500 খরচ, 5 order।

<details markdown="1"><summary>উত্তর</summary>

**কেউ না।** A এর CPA ৳200, B এর ৳300, কিন্তু 3 আর 5 order এ ভাগ্যই বড়। আর একটা order কম এলেই A এর CPA ৳300 হতো। দুটোকেই 10 order পর্যন্ত চলতে দাও, অথবা target এর 2 গুণ খরচে 0 order হলে থামাও।

</details>

## 6. Retargeting এর ROAS 9

Budget এর 20 ভাগ retargeting এ সরালে। ওটার ROAS 9। সপ্তাহে মোট order আগে ছিল 100, এখন 101।

<details markdown="1"><summary>উত্তর</summary>

ROAS 9 সত্যি, কিন্তু অর্থহীন। যারা এমনিতেই কিনত, তাদের কৃতিত্ব নিচ্ছে। **মোট order নড়েনি**, তাই budget ফেরত দাও। বিচার সবসময় মোট delivered order দিয়ে।

</details>

## 7. Google Ads "কাজ করে না"

AC repair। খরচ ৳6,000, 300 click, 6 order। Search terms এ 180টা click এসেছে "ac repair course" আর "ac technician job" থেকে।

<details markdown="1"><summary>উত্তর</summary>

CPA ৳1,000। কিন্তু কাজের click মাত্র 120টা, মানে ৳2,400 এর। ওটুকু ধরলে CPA **৳400** আর CVR 5%। Campaign খারাপ না, **negative keyword নেই**। `course`, `job`, `technician`, `training`, `chakri` যোগ করো।

</details>

## 8. নতুন page 24 ভাগ ভালো?

A: 2,000 visitor, 50 order। B: 2,000 visitor, 62 order।

<details markdown="1"><summary>উত্তর</summary>

p = **0.25**। দুটো page হুবহু এক হলেও এমন বা এর চেয়ে বড় পার্থক্য চারবারে একবার দেখা যেত। এখনও কিছু প্রমাণ হয়নি। আগে ঠিক করা sample size পর্যন্ত চালাও।

```bash
python3 tools/marketing.py abtest --a-visitors 2000 --a-orders 50 --b-visitors 2000 --b-orders 62
```

</details>

## 9. একই CPA, দুই জায়গা

ঝকঝকে বক্স, CPA ৳290 দুই জায়গাতেই, confirm 90%। ঢাকায় delivery হয় 92%, বাইরে 70%।

<details markdown="1"><summary>উত্তর</summary>

Break even ঢাকায় **৳378**, বাইরে **৳256**। প্রতি order এ ঢাকায় ৳88 লাভ, বাইরে ৳34 লোকসান। গড় দেখলে এটা ধরা পড়ত না। বাইরে delivery charge আগে নাও, না হলে আপাতত বন্ধ।

</details>

## 10. প্রথম order এ লোকসান, তবু চালাব?

ঝকঝকে বক্স, CPA ৳370, break even ৳339। Delivered হয় 76.5%। যারা পায়, তাদের 30% আরও একবার কেনে, তাতে থাকে ৳460।

<details markdown="1"><summary>উত্তর</summary>

প্রথম order এ লোকসান ৳31। Repeat থেকে আসে 0.765 × 0.30 × 460 = ৳106। শেষে প্রতি order এ **৳75 লাভ**। চালানো যায়, তিন শর্তে: 30% টা তোমার নিজের মাপা, আন্দাজ না। দ্বিতীয় order আসা পর্যন্ত cash আছে। আর দ্বিতীয় বার বিক্রির message সত্যিই পাঠাচ্ছ।

</details>

## প্রতিবার এই ক্রমে দেখো

1. Tracking ঠিক আছে তো?
2. Delivered আর VAT ধরে CPA কত?
3. CPM, CTR, CVR এর কোনটা নড়েছে?
4. যথেষ্ট order হয়েছে, নাকি ভাগ্য?
5. **মোট** order বাড়ল?

## এগোনোর আগে

- [ ] 10টার অন্তত 7টা না দেখে পেরেছ
- [ ] যেগুলো ভুল হয়েছে, সেই module আবার পড়েছ
- [ ] নিজের গত সপ্তাহের report এই পাঁচ ধাপে দেখেছ
