# Portfolio 2: Healthcare & Life Sciences — Clinical AI Governance & SaMD Compliance

## Executive Scenario
A multi-hospital health system deploying clinical NLP summarization and radiology triage models under the **HIPAA Security Rule (45 CFR Part 164)**, **FDA Software as a Medical Device (SaMD) PCCP guidance**, and **NIST AI RMF 1.0**.

## Delivered Artifacts
1. **`Clinical_AI_Governance_Charter.pdf` / `.md`**: Executive governance policy establishing HIPAA Safe Harbor PHI scrubbing, FDA Predetermined Change Control Plan (PCCP) drift gates (`<= 2.0%`), and mandatory Human-in-the-Loop (HITL) clinical escalation (`< 0.92` confidence).
2. **`phi_redaction_hitl_validator.py` & `clinical_governance_audit_sample.json`**: Automated Python pipeline stripping HIPAA identifiers (`SSN`, `MRN`, `DOB`, `PHONE`, `EMAIL`) and routing critical pathologies to attending physicians.
3. **`clinical_samd_risk_matrix.csv`**: Clinical hazard traceability matrix mapping EHR, radiology, and sepsis workflows to regulatory controls.
