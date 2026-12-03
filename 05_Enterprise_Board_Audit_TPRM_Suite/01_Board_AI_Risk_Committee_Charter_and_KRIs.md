# Board AI Risk Committee Charter & Q4 2026 KRI Briefing

**Architect:** Jeffrey Patterson (UKAS Certified: ISO/IEC 42001, ISO/IEC 42006, ETSI EN 304 223)

## Three Lines of Defense & Quantitative Risk Appetite
- **1st Line (AI Engineering & Product):** Enforces CI/CD policy-as-code gates (`DISPARATE_IMPACT >= 0.80`, `PHI_LEAK == 0`, SHA-256 weight verification).
- **2nd Line (Enterprise AI GRC & Risk):** Independent validation, ISO/IEC 42001 Annex A control testing, TPRM/AI-BOM governance, and M365 Copilot / Purview DSPM guardrails.
- **3rd Line (Internal Audit):** Independent assurance to the Board Audit & Risk Committee.

## Q4 2026 Key Risk Indicator (KRI) Scorecard
| KRI Metric | Threshold | Q4 Actual | Status |
|---|---|---|---|
| Production Drift (KL-Divergence) | <= 15.0% | 6.4% | GREEN |
| ECOA Disparate Impact Ratio | >= 0.80 | 0.87 | GREEN |
| Clinical HITL Escalation (<0.92 Conf) | 100% | 100% | GREEN |
| Automated Kill-Switch Containment SLA | <= 120s | 42s | GREEN |

*Download `Board_AI_Risk_Committee_Charter_and_KRIs.pptx` (click **View raw**) for the full 8-slide executive deck.*
