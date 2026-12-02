# Portfolio 4: Defense, Aerospace & Critical Infrastructure — Sovereign Air-Gapped AI Governance

## Executive Scenario
A major defense aerospace contractor deploying localized LLMs on an air-gapped network to parse satellite telemetry, synthesize drone maintenance logs, and triage critical infrastructure anomalies under **CMMC 2.0 Level 2**, **NIST SP 800-171/172**, **FedRAMP High**, **MITRE ATLAS**, and the **DoD Responsible AI (RAI) Toolkit**.

## Delivered Artifacts
1. **`docker-compose.yml` & `cmmc_crypto_validator.py`**: Hardened zero-egress container topology (`read_only: true`, `cap_drop: [ALL]`, `internal: true`) paired with an automated SHA-256 cryptographic model verifier, malicious pickle opcode scanner, and live CMMC 2.0 compliance scorecard generator (`cmmc_compliance_scorecard.json`).
2. **`MITRE_ATLAS_Adversarial_Defense.md`**: Dual-LLM ingress/egress vetting architecture mitigating prompt injection (`AML.T0051`), CUI exfiltration (`AML.T0024`), and supply chain tampering (`AML.T0010`).
3. **`CMMC_FedRAMP_Sovereign_Playbook.pdf` & `cmmc_2_0_control_matrix.csv`**: Board-ready compliance playbook defining FedRAMP High cross-domain data boundaries, CMMC 2.0 Level 2 controls, and a 60-second kill-switch / DFARS 72-hour incident protocol.
