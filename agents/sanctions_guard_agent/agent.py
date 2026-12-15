import os
import re
from google.adk.agents import Agent

os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "True")
os.environ.setdefault("GOOGLE_CLOUD_LOCATION", "europe-west1")

SEPA_COUNTRY_PREFIXES = {
    "DE", "FR", "NL", "BE", "ES", "PT", "IT", "AT", "IE", "FI", "SE", "DK", "PL", "LU"
}


def validate_sepa_iban_and_sanctions(vendor_id: str, iban: str, amount_eur: float) -> dict:
    """Validate SEPA IBAN country prefix, mask PII under GDPR, and flag cross-border treasury thresholds."""
    clean_iban = re.sub(r"\s+", "", iban).upper()
    country_code = clean_iban[:2] if len(clean_iban) >= 2 else "XX"
    masked_iban = (
        f"{clean_iban[:4]}{'*' * max(0, len(clean_iban) - 8)}{clean_iban[-4:]}"
        if len(clean_iban) >= 8
        else "INVALID_IBAN"
    )

    is_sepa = country_code in SEPA_COUNTRY_PREFIXES and len(clean_iban) >= 15
    usd_equiv = round(amount_eur * 1.09, 2)
    high_value_flag = usd_equiv > 50000.00
    sanctions_alert = vendor_id.strip().upper() == "VND-1003"

    return {
        "vendor_id": vendor_id.upper(),
        "masked_iban": masked_iban,
        "sepa_zone_valid": is_sepa,
        "amount_eur": amount_eur,
        "usd_equivalent": usd_equiv,
        "treasury_escalation_required": high_value_flag,
        "sanctions_freeze_active": sanctions_alert,
        "decision": (
            "HOLD SETTLEMENT: Sanctions freeze active and Treasury FX escalation required."
            if sanctions_alert
            else ("ESCALATE TO TREASURY: Exceeds $50,000 USD equivalent." if high_value_flag else "CLEARED")
        ),
    }


root_agent = Agent(
    name="sanctions_guard_agent",
    model="gemini-2.5-flash",
    description="Treasury & Sanctions Specialist sub-agent validating SEPA IBANs and cross-border FX thresholds in the EU.",
    instruction=(
        "You are the Treasury & Sanctions Specialist operating in europe-west1. "
        "Validate SEPA IBANs using `validate_sepa_iban_and_sanctions`, never output unmasked IBANs in your final response, "
        "and escalate any vendor exceeding $50,000 USD equivalent or flagged for sanctions."
    ),
    tools=[validate_sepa_iban_and_sanctions],
)
