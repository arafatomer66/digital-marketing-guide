"""চালাও: python3 tools/test_capi.py। Network লাগে না, কিছু পাঠায় না।"""
import hashlib
import io
import json
import unittest
from unittest import mock

import capi

NOW = 1_800_000_000
ORDER = dict(order=10482, value=990, phone="01712-345678", ip="203.0.113.7", agent="UA", url="https://example.com/t", now=NOW)


class Capi(unittest.TestCase):
    def test_phone_formats_match(self):
        for raw in ("01712-345678", "+880 1712 345678", "008801712345678", "1712345678"):
            self.assertEqual(capi.clean_phone(raw), "8801712345678")
        with self.assertRaises(ValueError):
            capi.clean_phone("নেই")

    def test_hash_only_what_should_be(self):
        u = capi.purchase(**ORDER, email=" A@Example.com ", fbp="fb.1.2.3")["user_data"]
        self.assertEqual(u["ph"], [hashlib.sha256(b"8801712345678").hexdigest()])
        self.assertEqual(u["em"], [hashlib.sha256(b"a@example.com").hexdigest()])
        self.assertEqual((u["client_ip_address"], u["fbp"]), ("203.0.113.7", "fb.1.2.3"))
        self.assertNotIn("fbc", u)

    def test_seven_days(self):
        capi.purchase(**ORDER, when=NOW - capi.WEEK)
        for bad in (NOW - capi.WEEK - 1, NOW + 60):
            with self.assertRaises(ValueError):
                capi.purchase(**ORDER, when=bad)

    def test_limits_and_test_code(self):
        e = capi.purchase(**ORDER)
        self.assertEqual(e["event_id"], "order-10482")
        self.assertNotIn("test_event_code", capi.body([e]))
        self.assertEqual(capi.body([e], "T1")["test_event_code"], "T1")
        for n in (0, 1001):
            with self.assertRaises(ValueError):
                capi.body([e] * n)

    def test_request(self):
        with mock.patch("urllib.request.urlopen", return_value=io.BytesIO(b'{"events_received": 1}')) as go:
            self.assertEqual(capi.send(capi.body([capi.purchase(**ORDER)]), "123", "secret"), {"events_received": 1})
        req = go.call_args[0][0]
        self.assertEqual(req.get_method(), "POST")
        self.assertNotIn("secret", req.full_url)      # token URL এ গেলে log এ থেকে যায়
        self.assertEqual(json.loads(req.data)["data"][0]["event_name"], "Purchase")


if __name__ == "__main__":
    unittest.main()
