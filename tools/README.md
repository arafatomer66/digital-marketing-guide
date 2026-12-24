# Calculator

Python 3 লাগে, আর কিছু install করতে হয় না। Repo টা নামিয়ে folder এর ভেতর থেকে চালাও।

| Command | কী বলে |
|---|---|
| `breakeven` | একটা order এ সর্বোচ্চ কত ads খরচ, return ধরে |
| `month` | এক মাসের আসল লাভ, repeat আর স্থায়ী খরচ সহ |
| `samplesize` | A/B test এ কত visitor লাগবে |
| `abtest` | পার্থক্যটা সত্যি নাকি ভাগ্য |
| `luck` | শুধু ভাগ্যে order কত ওঠানামা করে |
| `utm` | একই নিয়মে লেখা UTM link |

```bash
python3 tools/marketing.py breakeven --price 990 --product 480 --packaging 30 \
  --cod-fee 10 --return-cost 150 --confirm 0.90 --deliver 0.85 --profit 100
```

```text
Delivered order এ থাকে : ৳470
Break even CPA          : ৳339
Break even ROAS         : 2.92
Target CPA              : ৳263
```

`capi.py` আলাদা: server থেকে Meta তে Purchase পাঠায়, `--send` না দিলে শুধু দেখায়। [কীভাবে](../advanced/03-capi-server.md)।

`confirm` আর `deliver` দশমিকে: 90 ভাগ মানে 0.90। Ads এ VAT লাগলে Ads Manager এর CPA কে 1.15 দিয়ে গুণ করে তুলনা করো।

Guide এর মূল হিসাবগুলো মেলে কিনা: `python3 tools/test_marketing.py` আর `python3 tools/test_capi.py`
