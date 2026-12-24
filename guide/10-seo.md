# 10. SEO আর AI search

> **সময়:** 10 ঘণ্টা শেখা, 3 থেকে 6 মাস ফল আসতে · **শেষে পারবে:** 20টা keyword বেছে, page বানিয়ে, Search Console এ ফল পড়তে

SEO হলো জমি কেনা, ads হলো ভাড়া। প্রথমে ভাড়া, পাশাপাশি একটু একটু জমি।

## Google কীভাবে কাজ করে

**Crawl** (page খুঁজে পায়) → **Index** (জমা রাখে) → **Rank** (সাজায়)। Page না দেখালে এই ক্রমেই খোঁজো কোথায় আটকেছে। Tool: [Google Search Console](https://search.google.com/search-console), free, প্রথম দিনেই বসাও।

## Search intent

| Intent | উদাহরণ | কোন page |
|---|---|---|
| জানতে চায় | "tiles er dag tolar upay" | Blog, video |
| তুলনা করে | "best floor cleaner bangladesh" | তুলনার লেখা |
| কিনতে চায় | "microfiber mop price in bd" | Product বা category page |
| জায়গা খোঁজে | "daraz customer care" | ওই brand এর page |

Intent ভুল হলে যত ভালো লেখাই হোক rank হবে না। Keyword লিখে search করে দেখো Google এখন কোন ধরনের page দেখাচ্ছে, সেটাই উত্তর।

## Keyword বাছাই

1. Google এ লিখে suggestion আর "People also ask" নাও
2. Google Ads এর Keyword Planner এ volume দেখো
3. মানুষ তিনভাবে লেখে: বাংলা, English, আর Banglish। তিনটাই দেখো।
4. প্রথমে লম্বা, নির্দিষ্ট keyword। "mop" না, "360 spin mop price in bangladesh"।
5. কেনার intent যেগুলোর, সেগুলো আগে

একটা page এর একটাই মূল বিষয়। কাছাকাছি keyword একই page এ, আলাদা page এ না।

## On page

- **Title:** মূল keyword আর লাভ, 60 অক্ষরের আশেপাশে
- **URL:** ছোট, পড়া যায়
- **H1** একটা, H2 তে মানুষের প্রশ্ন
- প্রথম অনুচ্ছেদেই উত্তর
- নিজের ছবি, alt লেখা সহ
- অন্য page এর সাথে internal link
- Product page এ **structured data** (দাম, stock, review)। [Rich Results Test](https://search.google.com/test/rich-results) এ যাচাই করো। যে review নেই, তা markup এ দিও না।

## Technical checklist

- [ ] HTTPS, একটাই version (www অথবা non www)
- [ ] sitemap.xml জমা দেওয়া
- [ ] robots.txt ভুলে সব আটকে দেয়নি
- [ ] JavaScript ছাড়াও মূল লেখা HTML এ আসে
- [ ] মুছে ফেলা page 301 দিয়ে নতুনটায় যায়
- [ ] Filter এর হাজার URL index হচ্ছে না, canonical ঠিক আছে

## Off page

Backlink মানে অন্য site তোমাকে সুপারিশ করছে। কাজের উপায়: নিজের data ছাপানো, সংবাদপত্র বা blogger কে গল্প দেওয়া, partner আর supplier এর site, স্থানীয় directory। **Link কিনো না**, ধরা পড়লে মাসের কাজ শেষ।

## Local SEO

দোকান বা service থাকলে **Google Business Profile** সবচেয়ে দ্রুত জয়। ঠিক category, আসল ছবি, সময়, আর প্রতি সপ্তাহে কয়েকটা review চাও। Review এর বদলে টাকা বা ছাড় দেওয়া Google এর নিয়মে নিষেধ।

## AI search (AEO বা GEO)

মানুষ এখন ChatGPT, Gemini আর Google এর AI উত্তরে জিজ্ঞেস করে। Google বলে তাদের AI উত্তরের জন্য আলাদা কৌশল লাগে না, সাধারণ SEO ই যথেষ্ট, আর `llms.txt` তারা দেখে না। অন্যদের নিশ্চিত formula কেউ জানে না। এগুলো যুক্তিসঙ্গত:

- প্রশ্ন headline এ, 2 লাইনে সরাসরি উত্তর, তারপর বিস্তারিত
- নিজের test, সংখ্যা, ছবি। AI সাধারণ কথা যেকোনো জায়গায় পায়।
- তুলনার table
- Brand এর নাম অন্য বিশ্বস্ত জায়গাতেও থাকা: review, news, forum, YouTube
- AI crawler কে ভুলে block না করা

AI উত্তরে click কমে, তাই শুধু "সংজ্ঞা" ধরনের লেখা কম লেখো। তুলনা, দাম আর নিজের অভিজ্ঞতা বেশি।

## AI দিয়ে 500 page ছাপানো?

না। মূল্যহীন page গণহারে বানানো Google এর spam নীতিতে পড়ে। AI দিয়ে খসড়া করো, কিন্তু নিজের তথ্য না থাকলে ছাপিও না।

একটা দোকান ধরে পুরো কাজ: [SEO, গভীরে](../advanced/04-seo.md)।

## এখন করো

1. Search Console বসাও, sitemap দাও।
2. 20টা keyword এর sheet: keyword, intent, কোন page, এখনকার position।
3. কেনার intent এর 3টা page ঠিক করো, আর জানার intent এর 2টা লেখা ছাড়ো।
4. প্রতি মাসে position 5 থেকে 15 এর page গুলো উন্নত করো। এখানে সবচেয়ে কম কষ্টে বেশি লাভ।

## এগোনোর আগে

- [ ] সব জরুরি page index হয়েছে
- [ ] 20টা keyword এর sheet আছে
- [ ] Search Console এ impression পড়তে পারো
