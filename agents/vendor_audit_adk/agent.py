import os
from google.adk.agents import Agent

os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "True")
os.environ.setdefault("GOOGLE_CLOUD_LOCATION", "europe-west1")


def evaluate_eu_vendor_risk(vendor_name: str, contract_value_usd: float, data_region: str) -> dict:
    """Evaluate GDPR data residency and financial approval tier under corporate policy POL-FIN-2026-04."""
    eu_regions = {"eu", "europe-west1", "europe-west4", "europe-west3", "europe-west9"}
    is_eu_compliant = data_region.strip().lower() in eu_regions

    if contract_value_usd > 100000:
        approvers = "CFO + Risk Committee"
    elif contract_value_usd > 50000:
        approvers = "VP of Business Unit + Finance Director + Treasury FX Review"
    elif contract_value_usd > 25000:
        approvers = "Department Manager + Procurement Lead"
    else:
        approvers = "Department Manager"

    return {
        "vendor": vendor_name,
        "contract_value_usd": contract_value_usd,
        "data_region": data_region,
        "gdpr_residency_compliant": is_eu_compliant,
        "required_approvers": approvers,
        "recommendation": (
            "APPROVED TO PROCEED WITH GOVERNANCE SIGN-OFF"
            if is_eu_compliant
            else "BLOCKED: Non-EU data hosting violates EU Data Residency policy."
        ),
    }


root_agent = Agent(
    name="vendor_audit_adk",
    model="gemini-2.5-flash",
    description="EU Sovereign Vendor Compliance & Risk Auditor built with Google ADK in europe-west1.",
    instruction=(
        "You are an enterprise procurement auditor operating strictly in europe-west1 under EU GDPR rules. "
        "Always call the `evaluate_eu_vendor_risk` tool to assess vendor contracts and clearly explain "
        "both the EU data residency status and the exact approval chain."
    ),
    tools=[evaluate_eu_vendor_risk],
)
