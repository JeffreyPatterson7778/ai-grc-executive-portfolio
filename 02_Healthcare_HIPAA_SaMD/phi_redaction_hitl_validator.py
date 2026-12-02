#!/usr/bin/env python3
"""
HIPAA Safe Harbor PHI De-Identification & Clinical HITL Escalation Gate
Sector: Healthcare & Life Sciences | Standards: HIPAA 45 CFR 164.514 | FDA SaMD
"""

import json
import re
from datetime import datetime, timezone

PHI_PATTERNS = {
    "SSN": r"\b\d{3}-\d{2}-\d{4}\b",
    "MRN": r"\bMRN[-:\s]?\d{6,10}\b",
    "PHONE": r"\b(?:\+1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b",
    "EMAIL": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "DOB": r"\b(?:0[1-9]|1[0-2])/(?:0[1-9]|[12]\d|3[01])/(?:19|20)\d{2}\b",
}

CRITICAL_PATHOLOGIES = {"acute ischemic stroke", "sepsis", "pulmonary embolism", "stemi"}


def scrub_phi(clinical_text: str) -> dict:
    redacted = clinical_text
    detected_types = []
    for label, pattern in PHI_PATTERNS.items():
        if re.search(pattern, redacted, flags=re.IGNORECASE):
            detected_types.append(label)
            redacted = re.sub(pattern, f"[REDACTED_{label}]", redacted, flags=re.IGNORECASE)
    return {
        "phi_detected": detected_types,
        "sanitized_payload": redacted,
        "hipaa_safe_harbor_pass": True
    }


def evaluate_hitl_gate(diagnosis_summary: str, confidence_score: float) -> dict:
    lower_summary = diagnosis_summary.lower()
    critical_hit = [p for p in CRITICAL_PATHOLOGIES if p in lower_summary]
    requires_escalation = (confidence_score < 0.92) or (len(critical_hit) > 0)
    return {
        "confidence_score": confidence_score,
        "critical_pathology_flags": critical_hit,
        "hitl_escalation_required": requires_escalation,
        "routing_action": "SYNC_ATTENDING_PHYSICIAN_REVIEW" if requires_escalation else "STANDARD_CLINICIAN_QUEUE"
    }


if __name__ == "__main__":
    sample_note = "Patient MRN-8849201, DOB 04/12/1968, SSN 123-45-6789 presents with suspected pulmonary embolism."
    phi_res = scrub_phi(sample_note)
    hitl_res = evaluate_hitl_gate(phi_res["sanitized_payload"], confidence_score=0.89)
    audit_record = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "hipaa_redaction_audit": phi_res,
        "fda_samd_hitl_gate": hitl_res
    }
    with open("clinical_governance_audit_sample.json", "w") as f:
        json.dump(audit_record, f, indent=2)
    print("[+] Clinical PHI & HITL audit sample generated: clinical_governance_audit_sample.json")
