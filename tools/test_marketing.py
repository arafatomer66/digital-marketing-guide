"""Guide এর সংখ্যাগুলো সত্যি মেলে কিনা। চালাও: python3 tools/test_marketing.py"""
import unittest

from marketing import ab_test, breakeven, luck, month, sample_size, utm

BOX = dict(price=990, product=480, packaging=30, cod_fee=10, return_cost=150, confirm=0.90)


class GuideNumbers(unittest.TestCase):
    def test_module_02(self):
        r = breakeven(**BOX, deliver=0.85, profit=100)
        self.assertEqual(r["margin"], 470)
        self.assertEqual(round(r["breakeven_cpa"]), 339)
        self.assertEqual(round(r["breakeven_roas"], 2), 2.92)
        self.assertEqual(round(r["target_cpa"]), 263)

    def test_fewer_returns(self):
        self.assertEqual(round(breakeven(**BOX, deliver=0.92)["breakeven_cpa"]), 378)

    def test_ltv_first_order(self):
        r = breakeven(**BOX, deliver=0.85)
        first = r["breakeven_cpa"] / r["delivered_rate"]
        self.assertAlmostEqual(first, 443.5, places=1)
        self.assertEqual(int(first) + 0.30 * 3 * 460, 857)

    def test_practice_reports(self):
        small = breakeven(650, 300, 20, 10, 130, confirm=.85, deliver=.80)["breakeven_cpa"]
        self.assertAlmostEqual(small, 195.5)
        self.assertAlmostEqual(180 * 1.15 - small, 11.5)
        self.assertEqual(12000 / 40, 300)
        self.assertEqual(1100 / 2500, 0.44)
        self.assertEqual((4500 - 3000) / (16 - 12), 375)
        self.assertEqual(6000 / 300 * 120 / 6, 400)
        self.assertEqual(round(ab_test(2000, 50, 2000, 62)["p_value"], 2), 0.25)
        dhaka, outside = (breakeven(**BOX, deliver=d)["breakeven_cpa"] for d in (.92, .70))
        self.assertEqual((round(dhaka), round(outside)), (378, 256))
        self.assertEqual((round(dhaka - 290), round(290 - outside)), (88, 34))
        first = breakeven(**BOX, deliver=.85)["breakeven_cpa"] - 370
        self.assertEqual((round(first), round(first + .765 * .30 * 460)), (-31, 75))
        self.assertEqual((18000 - 12000) / (48 - 40), 750)

    def test_luck_table(self):
        for n, low, high, cheap, dear in ((5, 2, 9, 167, 750), (10, 5, 15, 200, 600),
                                          (30, 21, 39, 231, 429), (100, 84, 117, 256, 357)):
            self.assertEqual(luck(n), (low, high))
            self.assertEqual((round(300 * n / high), round(300 * n / low)), (cheap, dear))

    def test_meta_rehearsal(self):
        self.assertEqual((round(263 / 1.15), round(339 / 1.15), round(21000 / 229)), (229, 295, 92))
        self.assertEqual((round(4450 / 14), round(3600 / 11), round(5900 / 29), round(21000 / 88)), (318, 327, 203, 239))
        self.assertAlmostEqual(64 * 470 - 14 * 150 - 21000 * 1.15, 3830)
        self.assertEqual((78 - 64, round(64 / 78, 2)), (14, 0.82))

    def test_linkedin_funnel(self):
        spend = 250 * 400
        self.assertEqual((250 * .08, 20 * .30, spend / 20, round(spend / 6), spend), (20, 6, 5000, 16667, 100000))

    def test_product_choice(self):
        for price, product, extra, cpa in ((450, 210, 20, 151), (850, 420, 29, 289)):
            self.assertEqual(round(breakeven(price, product, extra, 0, 130, .90, .85)["breakeven_cpa"]), cpa)

    def test_cash_tied_up(self):
        self.assertEqual(10 * 990 * 7 + 10 * 510 * 15 + 13 * 250 * 7, 168550)
        per_daily_delivery = 990 * 7 + 510 * 15 + 250 * 7 / .765
        self.assertEqual(round(85000 / per_daily_delivery), 5)
        self.assertEqual(10 * 990 * (7 - 3), 39600)
        gain = breakeven(**BOX, deliver=.92)["breakeven_cpa"] - breakeven(**BOX, deliver=.85)["breakeven_cpa"]
        self.assertEqual(round(gain), 39)

    def test_exam_and_calls(self):
        self.assertEqual(round(breakeven(1200, 600, 30, 12, 150, .90, .80)["breakeven_cpa"]), 375)
        self.assertAlmostEqual(100 / (1000 * .01 * .02), 500)
        self.assertEqual(60 * 200 / 6, 2000)
        self.assertAlmostEqual(60 * 200 / (60 * .8 * .5 / 3), 1500)

    def test_growth_story(self):
        stages = [
            (dict(orders=120, cpa=250, confirm=.90, deliver=.85, aov=990, margin=470), 92, 91080, 10840),
            (dict(orders=600, cpa=270, confirm=.92, deliver=.88, aov=1150, margin=560, repeat=100, repeat_cost=10,
                  fixed=60000), 486, 673900, 95260),
            (dict(orders=2200, cpa=290, confirm=.93, deliver=.90, aov=1350, margin=600, repeat=900, repeat_cost=10,
                  fixed=700000), 1841, 3700350, 266850),
            (dict(orders=7000, cpa=320, confirm=.94, deliver=.92, aov=1500, margin=650, repeat=6000, repeat_cost=10,
                  fixed=3500000), 6054, 18081000, 1956200),
        ]
        for inputs, delivered, revenue, profit in stages:
            r = month(return_cost=150, **inputs)
            self.assertEqual((r["delivered"], r["revenue"], round(r["profit"])), (delivered, revenue, profit))
        no_repeat = month(return_cost=150, **{**stages[3][0], "repeat": 0})
        self.assertEqual(round(no_repeat["profit"]), -1883800)

    def test_ab(self):
        self.assertTrue(4500 < sample_size(0.025, 0.035) < 4600)
        self.assertLess(ab_test(4600, 115, 4600, 161)["p_value"], 0.05)
        self.assertGreater(ab_test(400, 10, 400, 14)["p_value"], 0.05)
        with self.assertRaises(ValueError):
            sample_size(0.02, 0.02)

    def test_utm(self):
        link = utm("https://example.com/box?ref=1&utm_source=old", "Facebook", "paid_social", "Box Sales Jan", "Sponge31 Hook A")
        self.assertEqual(link, "https://example.com/box?ref=1&utm_source=facebook&utm_medium=paid_social"
                               "&utm_campaign=box_sales_jan&utm_content=sponge31_hook_a")


if __name__ == "__main__":
    unittest.main()
