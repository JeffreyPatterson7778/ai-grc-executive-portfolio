# Clinical AI Governance & SaMD Risk Management Charter
**Sector:** Healthcare & Life Sciences  
**Applicable Frameworks:** HIPAA Security Rule (45 CFR Part 164) | FDA SaMD Guidance & PCCP | NIST AI RMF 1.0

## 1. Executive Mandate
This charter establishes clinical safety, patient privacy, and regulatory governance controls for generative and predictive AI models supporting radiology triage, clinical documentation synthesis, and patient risk stratification across a multi-hospital health system.

## 2. HIPAA Security Rule & PHI Zero-Leak Architecture
* **Automated Safe Harbor De-Identification (45 CFR § 164.514):** All clinical notes and EHR payloads pass through an automated NER + deterministic regex scrubbing pipeline stripping all 18 HIPAA identifiers before LLM context injection.
* **Encryption & Audit Controls (§ 164.312):** End-to-end TLS 1.3 in transit, AES-256 at rest, and immutable cryptographic audit logging of every prompt, model version, and clinician override under active Business Associate Agreements (BAAs).

## 3. FDA Software as a Medical Device (SaMD) & PCCP Controls
* **Predetermined Change Control Plan (PCCP):** Model weight updates, retraining cycles, and prompt-template modifications are locked behind gated validation benchmarks. Any sensitivity/specificity shift exceeding `2.0%` triggers mandatory regulatory review prior to clinical release.
* **Subgroup Clinical Equity:** Pre-deployment validation requires stratified AUROC and calibration verification across age, biological sex, and race/ethnicity cohorts to prevent diagnostic disparity.

## 4. Mandatory Human-in-the-Loop (HITL) Escalation Protocol
* **Advisory-Only Boundary:** Clinical AI systems operate strictly as decision-support tools; autonomous diagnosis or order execution is prohibited.
* **Confidence Threshold Escalation:** Any triage output scoring below a `0.92` calibrated confidence threshold—or flagging critical pathology (e.g., acute stroke, sepsis, pulmonary embolism)—triggers an immediate synchronous alert to a board-certified attending physician.
