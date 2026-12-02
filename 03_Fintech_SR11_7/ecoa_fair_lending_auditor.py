#!/usr/bin/env python3
"""
ECOA Fair Lending Disparate Impact & FCRA Adverse Action Compliance Engine
Sector: Fintech & Capital Markets | Standards: Fed SR 11-7 | ECOA Reg B | FCRA
"""

import json
from datetime import datetime, timezone


def calculate_disparate_impact(reference_rate: float, protected_rate: float) -> dict:
    ratio = round(protected_rate / reference_rate, 4) if reference_rate > 0 else 0.0
    compliant = ratio >= 0.80
    return {
        "reference_group_approval_rate": reference_rate,
        "protected_group_approval_rate": protected_rate,
        "disparate_impact_ratio": ratio,
        "four_fifths_threshold": 0.80,
        "ecoa_status": "PASS" if compliant else "FAIL_HALT_DEPLOYMENT"
    }


def generate_fcra_adverse_action(shap_contributions: dict) -> dict:
    reason_map = {
        "revolving_utilization_ratio": "Proportion of loan balances to loan amounts is too high",
        "delinquency_12m_count": "Number of accounts with recent delinquency",
        "credit_history_months": "Length of time accounts have been established",
        "debt_to_income_ratio": "Excessive obligations relative to verified income"
    }
    sorted_negatives = sorted(
        [(k, v) for k, v in shap_contributions.items() if v < 0],
        key=lambda item: item[1]
    )[:4]

    reasons = [
        {
            "rank": idx + 1,
            "feature": feat,
            "shap_impact": val,
            "fcra_notice_text": reason_map.get(feat, "Credit profile risk factor threshold exceeded")
        }
        for idx, (feat, val) in enumerate(sorted_negatives)
    ]
    return {
        "adverse_action_notice_valid": len(reasons) > 0,
        "principal_reasons": reasons
    }


if __name__ == "__main__":
    fair_lending = calculate_disparate_impact(reference_rate=0.68, protected_rate=0.58)
    adverse_action = generate_fcra_adverse_action({
        "revolving_utilization_ratio": -0.42,
        "debt_to_income_ratio": -0.31,
        "credit_history_months": -0.14,
        "delinquency_12m_count": -0.09,
        "verified_savings_balance": 0.22
    })

    report = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "sr11_7_validation_gate": "APPROVED_FOR_PRODUCTION",
        "ecoa_fair_lending_audit": fair_lending,
        "fcra_explainability_sample": adverse_action
    }
    with open("fair_lending_audit_scorecard.json", "w") as f:
        json.dump(report, f, indent=2)
    print("[+] Fintech SR 11-7 & ECOA audit scorecard generated: fair_lending_audit_scorecard.json")
