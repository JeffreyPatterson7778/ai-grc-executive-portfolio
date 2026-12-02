# Enterprise AI Governance, Risk & Compliance (GRC) Director Portfolio Suite
**Architect:** Jeffrey Patterson  
**Core Stack:** NIST AI RMF 1.0 • ISO/IEC 42001 • EU AI Act • HIPAA / FDA SaMD • Fed SR 11-7 / ECOA / FCRA • CMMC 2.0 Level 2 / NIST SP 800-171 / MITRE ATLAS / DoD RAI

## Four-Quadrant Executive Portfolio Architecture

| Quadrant | Industry Sector | Primary Frameworks | Key Technical & Governance Artifacts |
| :--- | :--- | :--- | :--- |
| **[01_Logistics_NIST_RMF](./01_Logistics_NIST_RMF)** | Logistics & Fleet Management | NIST AI RMF, EU AI Act, ISO/IEC 42001 | `AI_Risk_Framework_Charter.pdf`, `logistics_ai_risk_register.csv` (Disparate Impact `>= 0.80` gate & `120s` Isolation Kill-Switch) |
| **[02_Healthcare_HIPAA_SaMD](./02_Healthcare_HIPAA_SaMD)** | Healthcare & Life Sciences | HIPAA Security Rule, FDA SaMD (PCCP), HITL | `Clinical_AI_Governance_Charter.pdf`, `phi_redaction_hitl_validator.py`, `clinical_samd_risk_matrix.csv` |
| **[03_Fintech_SR11_7](./03_Fintech_SR11_7)** | Fintech & Capital Markets | Fed SR 11-7, ECOA (Reg B), FCRA, GLBA | `Fintech_SR11_7_MRM_Playbook.pdf`, `ecoa_fair_lending_auditor.py`, `sr11_7_model_inventory_matrix.csv` |
| **[04_Defense_CMMC_AirGapped](./04_Defense_CMMC_AirGapped)** | Defense, Aerospace & Critical Infrastructure | CMMC 2.0 Level 2, NIST SP 800-171/172, FedRAMP High, MITRE ATLAS, DoD RAI | `docker-compose.yml` (Zero-Egress Air-Gapped Enclave), `cmmc_crypto_validator.py` (SHA-256 & Pickle Scanner), `CMMC_FedRAMP_Sovereign_Playbook.pdf`, `MITRE_ATLAS_Adversarial_Defense.md` |

| **05_Enterprise_Board_Audit_TPRM_Suite** | Cross-Industry Enterprise GRC & M365 Copilot | ISO/IEC 42001 & 42006, NIST AI RMF 1.0, MITRE ATLAS, Purview DSPM | `Board_AI_Risk_Committee_Charter_and_KRIs.pptx`, `ISO42001_NIST_AI_RMF_Audit_and_CAPA_Workpaper.xlsx`, `AI_TPRM_Vendor_Risk_and_AIBOM_Workbook.xlsx`, `AI_Incident_Response_and_Apex_Mobility_GRC_Playbook.docx`, `Apex_Mobility_Asset_Inventory_and_Threat_Matrix.xlsx` |
