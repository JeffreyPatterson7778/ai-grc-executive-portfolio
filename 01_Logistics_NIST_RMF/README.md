# Portfolio 1: Enterprise AI Governance & Risk Framework — Logistics & Fleet Management

## Executive Scenario
A national freight and fleet logistics operator deploying predictive routing models, driver safety telematics, and generative manifest assistants across high-risk operational corridors. This governance suite enforces continuous compliance across **NIST AI RMF 1.0**, **ISO/IEC 42001**, and **EU AI Act** high-risk transport obligations.

## Delivered Artifacts
1. **`AI_Risk_Framework_Charter.pdf` / `.md`**: Board-ready enterprise charter establishing regulatory alignment, pre-deployment Disparate Impact gating (`>= 0.80`), real-time drift thresholds (`15%` soft-cap), and a 3-phase automated Isolation Kill-Switch (`< 120s` rollback).
2. **`logistics_ai_risk_register.csv`**: Quantitative risk matrix mapping fleet telemetry, route optimization, and hazmat classification models to NIST AI RMF (`MAP`, `MEASURE`, `MANAGE`), EU AI Act Articles 9–15, and ISO 42001 Annex A controls.

## Executive Governance Architecture
- **Pre-Deployment Gate:** Automated dataset lineage verification and fairness testing blocking any model scoring below a `0.80` Disparate Impact Ratio.
- **Runtime Kill-Switch:** Phased escalation from `50%` API throttling (Phase 1) to Shadow Mode isolation (Phase 2) to full endpoint severance and deterministic fallback within 120 seconds (Phase 3).
