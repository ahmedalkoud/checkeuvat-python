"""Zero-dependency client (urllib). Honest limits: VAT format/checksum only,
NOT live VIES; IBAN MOD-97 only; Peppol format only. Inputs not stored.
Beta free/metered, billing not active. Docs: https://checkeuvat.com/en/api/"""
import json, time, urllib.request, urllib.error
DEMO_KEY="cev_demo_f4c9b9d97e2b5411cd767c2475c9caf0"  # public demo key, 10/min 100/day per IP - get a free beta key for real use
class CheckEUVATError(Exception):
    def __init__(self,status,payload):
        super().__init__(f"CheckEUVAT API error {status}: {payload}")
        self.status=status; self.payload=payload
class CheckEUVAT:
    def __init__(self,api_key=DEMO_KEY,base_url="https://checkeuvat.com/api/v1",timeout=15):
        self.api_key=api_key; self.base_url=base_url.rstrip("/"); self.timeout=timeout
    def _req(self,method,path,body=None):
        data=json.dumps(body).encode() if body is not None else None
        req=urllib.request.Request(self.base_url+path,data=data,method=method,
            headers={"Authorization":f"Bearer {self.api_key}","Content-Type":"application/json","Accept":"application/json","User-Agent":"checkeuvat-python/0.1.0"})
        for attempt in (1,2):  # one retry on transient connection reset
            try:
                with urllib.request.urlopen(req,timeout=self.timeout) as r:
                    return json.loads(r.read().decode())
            except urllib.error.HTTPError as e:
                raw=e.read().decode(errors="replace")
                try: payload=json.loads(raw)
                except ValueError: payload=raw
                raise CheckEUVATError(e.code,payload) from None
            except (urllib.error.URLError, ConnectionError):
                if attempt==2: raise
                time.sleep(1)
    def health(self): return self._req("GET","/health")
    def usage(self): return self._req("GET","/usage")
    def validate_vat(self,vat_number,country=None):
        b={"vat_number":vat_number}
        if country: b["country"]=country
        return self._req("POST","/vat/validate",b)
    def validate_vat_bulk(self,vat_numbers):
        if len(vat_numbers)>100: raise ValueError("bulk max 100 items")
        return self._req("POST","/vat/validate/bulk",{"vat_numbers":list(vat_numbers)})
    def validate_iban(self,iban): return self._req("POST","/iban/validate",{"iban":iban})
    def validate_iban_bulk(self,ibans):
        if len(ibans)>100: raise ValueError("bulk max 100 items")
        return self._req("POST","/iban/validate/bulk",{"ibans":list(ibans)})
    def validate_peppol(self,participant_id): return self._req("POST","/peppol/validate",{"participant_id":participant_id})
    def mandates(self): return self._req("GET","/e-invoicing/mandates")
    def mandate(self,country): return self._req("GET",f"/e-invoicing/mandates/{country.upper()}")
    @staticmethod
    def create_beta_key(email=None):
        """POST /keys for a free beta key (60/min, 1000/day). No auth needed."""
        body={} if not email else {"email":email}
        c=CheckEUVAT(api_key=""); return c._req("POST","/keys",body)
