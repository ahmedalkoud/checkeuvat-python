# checkeuvat (Python)
Zero-dependency client for the CheckEUVAT beta API.
**Honest limits (read first):** VAT = format/check-digit only, **NOT live VIES** and does not confirm registration. IBAN = structure/length/MOD-97 only, no account existence, holder name or Verification of Payee. Peppol = format/checksum only, reachability not confirmed. Inputs are processed in memory and not stored (metering stores counts only). Beta is free and metered; billing is not active. Docs: https://checkeuvat.com/en/api/ · OpenAPI: https://checkeuvat.com/api/openapi.json · MCP: POST https://checkeuvat.com/mcp
## Install (once published)
`pip install checkeuvat` — or from source: `pip install .`
## Quick start
```python
from checkeuvat import CheckEUVAT, DEMO_KEY
client = CheckEUVAT(api_key=DEMO_KEY)  # public demo: 10/min, 100/day per IP
print(client.validate_vat("DE136695976")["data"])   # format/checksum only, NOT VIES
print(client.validate_iban("DE89370400440532013000")["data"])
print(client.validate_peppol("0208:0875019232")["data"])
print(client.mandate("DE")["data"])
print(client.usage()["data"])
# Free beta key (60/min, 1000/day): CheckEUVAT.create_beta_key()
```
Auth: `Authorization: Bearer <key>` (or `X-API-Key`). Errors raise `CheckEUVATError` with `.status`/`.payload`.
## Tests
`python -m unittest discover -s tests -v` (few live calls, demo key).
MIT.
