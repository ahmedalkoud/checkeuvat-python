from checkeuvat import CheckEUVAT, DEMO_KEY
c=CheckEUVAT(DEMO_KEY)
print(c.validate_vat("DE136695976")["data"])
print(c.validate_iban("DE89370400440532013000")["data"])
print(c.mandate("FR")["data"])
