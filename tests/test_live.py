import unittest
from checkeuvat import CheckEUVAT, DEMO_KEY, CheckEUVATError
class Live(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.c=CheckEUVAT(DEMO_KEY)
    def test_health(self): self.assertTrue(self.c.health()["ok"])
    def test_vat_format_checksum_not_vies(self):
        d=self.c.validate_vat("DE136695976")["data"]
        self.assertTrue(d["format_valid"]); self.assertFalse(d["registration_confirmed"])
    def test_iban_mod97(self):
        d=self.c.validate_iban("DE89370400440532013000")["data"]
        self.assertTrue(d["valid"]); self.assertIsNone(d["account_holder"])
    def test_mandate_de(self): self.assertEqual(self.c.mandate("DE")["data"]["country"],"DE")
    def test_bad_key_401(self):
        with self.assertRaises(CheckEUVATError) as ctx: CheckEUVAT("bad").validate_vat("DE136695976")
        self.assertEqual(ctx.exception.status,401)
if __name__=="__main__": unittest.main()
