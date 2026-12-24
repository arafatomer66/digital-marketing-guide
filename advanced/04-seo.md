# গভীরে 4: SEO, একটা দোকান ধরে পুরো কাজ

> **সময়:** 10 ঘণ্টা · **শেষে পারবে:** keyword থেকে page map, product page, schema আর মাসের রুটিন নিজে করতে

[Module 10](../guide/10-seo.md) এর পরের ধাপ। উদাহরণ: ঝকঝকে বক্সের দোকান।

## 1. Keyword থেকে page map

100টা keyword মানে 100টা page না। Google এ search করে দেখো: দুটো keyword এ যদি প্রথম পাতার বেশিরভাগ ফল একই হয়, ওরা **একটা page**।

| Page | মূল keyword | একই page এ আরও | Intent |
|---|---|---|---|
| `/mop` | mop price in bangladesh | spin mop price, মপ দাম | কেনা, তুলনা |
| `/mop/spin-mop-360` | 360 spin mop | bucket mop price | কেনা |
| `/blog/tiles-dag` | tiles er dag tolar upay | টাইলসের দাগ তোলার উপায় | জানা |
| `/blog/mop-kivabe-bachben` | best mop bangladesh | কোন mop ভালো | তুলনা |

প্রতিটা blog থেকে মেলে এমন একটা category page এ link দাও। Blog মানুষ আনে, category বিক্রি করে।

**কোনটা আগে:** কেনার intent, প্রথম পাতায় ছোট site ও আছে, আর তোমার কাছে জিনিসটা আছে। তিনটাই হ্যাঁ হলে আগে।

## 2. Category page, যেটা সবাই ফাঁকা রাখে

1. H1 আর 2 লাইনে কাদের জন্য কোনটা
2. Product, দাম সহ
3. ছোট তুলনার table: কোনটা কোন মেঝেতে
4. 4 থেকে 6টা সত্যি প্রশ্ন, inbox থেকে নেওয়া
5. সম্পর্কিত category

## 3. Product page

- Supplier এর description copy কোরো না, আরও 50টা দোকানে ওটাই আছে
- নিজের তোলা ছবি, মাপ, ওজন, কোথায় কাজ করবে না
- দাম, stock, delivery, ফেরতের নিয়ম লেখায় থাকবে, শুধু ছবিতে না
- Stock শেষ হলে page মুছো না। আসবে কবে লেখো, কাছের জিনিস দেখাও।

## 4. Product schema

যে page এ কেনা যায়, Google ওটাকে **merchant listing** বলে। যেখানে শুধু তথ্য, সেটা **product snippet**। দোকানের জন্য প্রথমটা।

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "360 Spin Mop, bucket সহ",
  "image": ["https://example.com/img/spin-mop.jpg"],
  "description": "Tiles আর mosaic মেঝের জন্য, 2টা microfiber head সহ।",
  "sku": "MOP360",
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/mop/spin-mop-360",
    "price": "1450",
    "priceCurrency": "BDT",
    "availability": "https://schema.org/InStock"
  }
}
</script>
```

Review সত্যি থাকলে, আর page এ দেখা গেলে তবেই rating যোগ করো। [Rich Results Test](https://search.google.com/test/rich-results) এ যাচাই করো, কোন ঘর বাধ্যতামূলক সেটা ওটাই বলে দেবে।

## 5. একই page, অনেক URL

Filter আর sort থেকে `/mop?color=blue&sort=price` এর মতো শত শত URL হয়। Google এর মতে সংকেতের জোর এই ক্রমে:

1. **Redirect**, পুরোনো URL আর লাগবে না এমন হলে
2. **`rel="canonical"`**, দুটোই খোলা রাখতে হলে
3. **Sitemap**, দুর্বল সংকেত

প্রতিটা মূল page নিজের দিকেই canonical দেবে। এই কাজে robots.txt বা noindex ব্যবহার করতে Google মানা করে।

## 6. Speed

| মাপ | লক্ষ্য | সাধারণ কারণ |
|---|---|---|
| LCP, বড় জিনিসটা আসা | 2.5 সেকেন্ড | বড় ছবি, slow server |
| INP, চাপ দিলে সাড়া | 200 ms | বেশি script, chat widget |
| CLS, লাফানো | 0.1 | মাপ ছাড়া ছবি, দেরিতে আসা banner |

তিনটাই লাগবে, আর **100 জনের 75 জনের** ক্ষেত্রে, mobile আলাদা করে। তাই নিজের ভালো ফোনে দেখে খুশি হইও না।

## 7. AI search

Google এর নিজের কথা, AI Overviews আর AI Mode নিয়ে:

- আলাদা কোনো কৌশল লাগে না, **সাধারণ SEO ই**। Page index হতে হবে আর snippet দেখানোর যোগ্য হতে হবে।
- বিশেষ schema লাগে না, `llms.txt` Search দেখে না
- AI উত্তরে আসার জন্য একই লেখার অনেক রূপ বানালে spam

ChatGPT বা অন্যদের নিয়ম আলাদা হতে পারে, ওদের নিশ্চিত formula কেউ জানে না। "AI ranking guarantee" কেউ বেচলে কিনো না।

## 8. Link, আর যা করলে বিপদ

- Link কেনা, বা **link এর বদলে free product দেওয়া** Google এর কাছে spam। Creator কে জিনিস দিলে link এ `rel="sponsored"` দিতে বলো।
- নিয়মের ভেতরে: নিজের test এর ফল ছাপানো, যেমন "12টা mop, 30 দিন"। Supplier আর partner এর "কোথায় পাবেন" page এ নাম থাকা।
- Review এর বদলে টাকা, ছাড় বা free জিনিস Google Business Profile এ নিষেধ, খারাপ review সরাতে দিলেও

## 9. মাসের রুটিন

| সপ্তাহ | কাজ, 2 ঘণ্টা করে |
|---|---|
| 1 | Search Console: position 5 থেকে 15 এর page, impression বেশি, click কম। Title আর প্রথম অনুচ্ছেদ ঠিক করো |
| 2 | একটা নতুন page, page map থেকে |
| 3 | পুরোনো 3টা page এ নতুন দাম, ছবি, internal link |
| 4 | Index হয়নি এমন page, 404, speed |

মাপো: **brand এর নাম ছাড়া** click, আর ওখান থেকে delivered order। শুধু impression বাড়া মানে কিছু না।

## হঠাৎ traffic পড়লে

1. Search Console এ কোন page, কোন keyword, কবে থেকে
2. Manual action বা security সমস্যা আছে?
3. নিজে কিছু বদলেছিলে? robots, noindex, URL
4. Position একই, click কম? তাহলে ফলের পাতাটা বদলেছে, তুমি না
5. সবার পড়েছে? [Search Status Dashboard](https://status.search.google.com) এ update দেখো

এক সপ্তাহের ওঠানামায় সব বদলে ফেলো না।

## এখন করো

1. 20টা keyword কে page map এ বসাও।
2. সেরা category page টা উপরের পাঁচ অংশে সাজাও।
3. একটা product page এ schema বসিয়ে যাচাই করো।

## এগোনোর আগে

- [ ] Page map এ কোনো দুটো page একই keyword এর জন্য লড়ছে না
- [ ] Schema যাচাই পাস
- [ ] মাসের রুটিন calendar এ
