# Adversarial Prompt Defense & Technical Vulnerability Architecture
**Sector:** Defense, Aerospace & Critical Infrastructure  
**Frameworks:** MITRE ATLAS | DoD Responsible AI (RAI) Toolkit | NIST AI 600-1

## 1. Strategic Threat Model
Defense aerospace engineers query localized LLMs to parse classified satellite telemetry, synthesize drone maintenance logs, and triage critical utility anomalies. Primary nation-state threat vectors include direct/indirect prompt injection via poisoned telemetry logs, Controlled Unclassified Information (CUI) exfiltration, and model inversion attacks.

## 2. Dual-LLM Vetting Topology
1. **Stage 1 — Ingress Guardrail Classifier (172.28.0.20):** A lightweight, deterministic local security classifier audits every incoming prompt and RAG telemetry chunk before inference. Queries matching adversarial jailbreak embeddings or unauthorized CUI extraction patterns are blocked at the proxy layer.
2. **Stage 2 — Sovereign Inference Enclave (172.28.0.10):** Vetted payloads pass over an internal-only Docker bridge network (`internal: true`) to the immutable Ollama runtime (`read_only: true`, `cap_drop: [ALL]`).
3. **Stage 3 — Egress Semantic & Token Filter:** Outbound responses undergo regex/NER scrubbing for ITAR/EAR markings, cryptographic keys, and telemetry coordinates before reaching the operator console.

## 3. MITRE ATLAS & DoD RAI Mitigation Matrix

| MITRE ATLAS Tactic & ID | Attack Scenario | Technical Mitigation Control | DoD RAI Pillar |
| :--- | :--- | :--- | :--- |
| **AML.T0051** (LLM Prompt Injection) | Malicious instruction hidden inside drone maintenance log triggers telemetry dump | Dual-LLM ingress vetting proxy + strict XML delimiter sandboxing | **Reliable & Safe** |
| **AML.T0024** (Exfiltration via Cyber Means) | Model coerced into encoding CUI into outbound API payload | Zero-egress Docker network (`internal: true`) + egress token/entropy filter | **Governable** |
| **AML.T0010** (ML Supply Chain Compromise) | Backdoored `.pkl` weights downloaded from public model hub | SHA-256 checksum enforcement + pickle opcode scanner (`cmmc_crypto_validator.py`) | **Traceable** |
| **AML.T0044** (Full ML Model Replication) | Iterative querying to extract fine-tuned aerospace weights | Per-operator rate limiting, logit masking, and semantic similarity query throttling | **Equitable & Secure** |
