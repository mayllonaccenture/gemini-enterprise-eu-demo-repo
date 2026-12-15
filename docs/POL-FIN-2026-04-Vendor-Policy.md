# Corporate Procurement & Vendor Onboarding Policy (POL-FIN-2026-04)

**Document ID:** POL-FIN-2026-04  
**Effective Date:** January 15, 2026  
**Jurisdiction:** European Union (GDPR & DORA Compliant)  
**Owner:** Enterprise Risk & Finance Governance  

## 1. Purpose & Scope
This policy governs the onboarding, financial approval thresholds, payment terms, and regulatory compliance checks required for all external vendors providing cloud, software, or operational services to European entities.

## 2. Financial Approval Thresholds (USD Equivalent)
All contracts and purchase orders must receive sequential sign-off based on total contract value (TCV):

| Contract Value Tier | Required Approvers | SLA |
| :--- | :--- | :--- |
| **Up to $25,000** | Department Manager | 2 Business Days |
| **$25,001 to $50,000** | Department Manager + Procurement Lead | 3 Business Days |
| **$50,001 to $100,000** | VP of Business Unit + Finance Director + Treasury FX Review | 5 Business Days |
| **Above $100,000** | Chief Financial Officer (CFO) + Risk Committee | 10 Business Days |

## 3. Payment Terms Governance
- **Standard Payment Terms:** Net 30 days from receipt of a valid electronic invoice.
- **Extended Payment Terms (Net 45 / Net 60):** Any vendor requesting **Net 60** payment terms requires an explicit **Payment Terms Exception** signed by the **Accounts Payable (AP) Director** and **Treasury Lead** prior to contract execution.

## 4. Mandatory Security & Regulatory Certifications (Tier 1 Vendors)
Any vendor classified as **Tier 1** (processing corporate data or critical infrastructure) must provide valid, non-expired certificates for:
1. **ISO/IEC 27001** (Information Security Management)
2. **SOC 2 Type II** (audited within the last 12 months)
3. **EU GDPR Data Processing Addendum (DPA)** with Standard Contractual Clauses (SCCs) or strict **EU Data Residency** guarantees (`eu` / `europe-west1`).
4. **DORA Compliance Attestation** (for ICT third-party service providers).

## 5. Sanctions & Frozen Account Escalation
- Vendors flagged with status `FROZEN`, `SANCTION_REVIEW`, or `BLOCKED` in the Enterprise ERP Ledger must have all pending settlements halted immediately.
- Cross-border FX settlements exceeding **$50,000 USD equivalent** must be validated by the **Treasury & Sanctions Specialist** before disbursement.
