# Algorithmic Credit & Model Risk Management (MRM) Playbook
**Sector:** Fintech & Capital Markets  
**Applicable Regulations:** Federal Reserve SR 11-7 | ECOA (Reg B) | FCRA | Gramm-Leach-Bliley Act (GLBA)

## 1. Executive Mandate
This playbook establishes institutional Model Risk Management (MRM), fair lending governance, and consumer data protection controls for machine learning credit underwriting, automated adverse action explainability, and capital markets anomaly models.

## 2. Federal Reserve SR 11-7 Three-Line Defense Governance
* **Conceptual Soundness & Documentation:** Every production model maintains an immutable Model Development Document (MDD) detailing feature lineage, training window stationarity, and economic rationale.
* **Independent Effective Challenge (Second Line):** Model Validation operates independently from model engineering, conducting pre-deployment backtesting, sensitivity stress testing, and challenger-model benchmarking before production sign-off.
* **Ongoing Monitoring & Outcomes Analysis:** Population Stability Index (PSI) is tracked daily. Any `PSI >= 0.25` triggers mandatory model recalibration or fallback to an approved deterministic scorecard.

## 3. ECOA (Regulation B) & FCRA Fair Lending Controls
* **Disparate Impact Gating (Four-Fifths Rule):** Approval rates across protected demographic proxies (BISG methodology) are audited pre-deployment and monthly. Any protected group scoring a Disparate Impact Ratio below `0.80` triggers immediate underwriting halt and reweighting.
* **FCRA & ECOA Adverse Action Explainability:** Black-box logits are prohibited from direct credit denials. Every adverse decision requires monotonic SHAP feature attribution mapped to standardized, consumer-comprehensible FCRA principal reason codes (top 4 negative factors).

## 4. GLBA Safeguards Rule & Non-Public Personal Information (NPI)
* **Zero-Retention Inference & Tokenization:** Customer NPI (SSNs, account numbers, tax identifiers) is tokenized prior to model scoring, with strict zero-data-retention agreements enforced across all inference endpoints.
