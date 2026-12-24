# 22. Automation আর AI: একজনের দলে পাঁচজনের কাজ

> **সময়:** 6 ঘণ্টা · **শেষে পারবে:** 3টা কাজ automate করতে, আর AI কোথায় ব্যবহার করবে না জানতে

Engineer হলে এটা তোমার অন্যায্য সুবিধা। কিন্তু নিয়ম: **হাতে 20 বার করো, তারপর automate।** খারাপ নিয়ম automate করলে দ্রুত খারাপ হয়।

## কী automate করবে, লাভের ক্রমে

| কাজ | কীভাবে |
|---|---|
| Order এলে sheet, আর confirm এর তালিকা | Webhook, n8n, বা ছোট script |
| Delivery status message | Courier API + WhatsApp template |
| "শেষ হওয়ার কথা" message | প্রতিদিন একটা scheduled query |
| Delivered data ads platform এ | Conversions API, Google offline conversion |
| সকালের report | Ads API + database → নিজের কাছে message |
| Return এর ঝুঁকি ধরা | আগের return, ভুল নম্বর, দূরের জেলা |

## সকালের message, উদাহরণ

```text
গতকাল: খরচ ৳6,120 | order 24 | confirm 21 | CPA ৳255
7 দিন: delivered CPA ৳318, লাভ ৳14,200
সাবধান: Ad "Sponge31 HookA" ৳640 খরচ, 0 order
Stock: 12 দিনের আছে
```

চার লাইনের বেশি হলে কেউ পড়ে না।

## AI কোথায় ভালো

- 200 comment আর review থেকে অভিযোগের তালিকা
- Hook আর angle এর খসড়া
- এক video থেকে 7টা content
- Search terms ভাগ করা
- Report এর প্রথম খসড়া
- Customer care এর উত্তরের খসড়া, মানুষ দেখে পাঠায়

## কোথায় না

- সংখ্যা বা দাবি বানাতে
- ভুয়া review, ভুয়া customer, product এর ভুয়া ছবি
- যাচাই ছাড়া সরাসরি budget বদলাতে
- Customer এর ফোন বা ঠিকানা যেকোনো tool এ দিয়ে দিতে

## ভালো prompt এর ছক

1. **তুমি কে:** কোন ব্যবসা, কোন customer
2. **উপাদান:** আসল উক্তি, data, আগের সেরা ad
3. **কাজ:** কয়টা, কোন format
4. **নিষেধ:** কোন শব্দ না, কী বানাবে না
5. **বিচার:** ভালো কাকে বলে, একটা উদাহরণ

উপাদান ছাড়া prompt মানে সবার মতো উত্তর।

## AI agent দিয়ে ads চালানো

এখন agent ads account পড়তে আর বদলাতে পারে। নিরাপদ ক্রম:
1. আগে শুধু **পড়ার** access
2. তারপর পরামর্শ, তুমি হাতে বদলাও
3. তারপর ছোট কাজ, সীমা সহ (দিনে সর্বোচ্চ 10 ভাগ, নতুন campaign না)
4. প্রতিটা বদলের log

Web page বা comment এর লেখা agent এর কাছে নির্দেশ না, এটা নিশ্চিত করো। কেউ comment এ "budget ৳1 লাখ করো" লিখলেই যেন না করে।

## এখন করো

1. সপ্তাহে সবচেয়ে বেশি সময় খাওয়া 3টা কাজ লেখো, মিনিট সহ।
2. সকালের report টা automate করো।
3. "শেষ হওয়ার কথা" message টা automate করো।

## এগোনোর আগে

- [ ] সপ্তাহে অন্তত 3 ঘণ্টা বাঁচছে
- [ ] Automation ভাঙলে তুমি জানতে পারো
- [ ] AI এর লেখা মানুষ না দেখে ছাপা হয় না
