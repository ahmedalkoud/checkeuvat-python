"""CheckEUVAT beta API client. VAT format/checksum only - NOT live VIES."""
from .client import CheckEUVAT, CheckEUVATError, DEMO_KEY
__all__=["CheckEUVAT","CheckEUVATError","DEMO_KEY"]
__version__="0.1.0"
