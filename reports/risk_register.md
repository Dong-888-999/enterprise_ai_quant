# Credit review pilot | Risk register

All risks are open until the named owner records evidence. Priorities reflect proposed consequences for this pilot. A pause freezes new assignments and preserves the audit trail. Only the named owner and pilot lead may authorize a documented restart.

| ID | Failure and priority | Trigger | Owner | Response and required evidence |
|---|---|---|---|---|
| R1 | Live decision affected · Critical | Any attempted write to a production endpoint | Engineering | Stop, revoke access and verify zero downstream changes. Repeat the isolation test. |
| R2 | Exposure of case data · Critical | Unapproved access or identifiable data in logs | Data steward | Suspend access, contain the incident and inspect access logs. Confirm remediation before restart. |
| R3 | Missed escalation · Critical | Any missed case classified as critical under the frozen rubric | Credit Risk | Pause, obtain blinded second review and inspect all cases sharing the failure pattern. |
| R4 | Excessive reliance on the score · High | Reviewer cites a contribution without verifying evidence | Operations | Quarantine the affected review, check evidence logs and retrain the reviewer. |
| R5 | Uneven coverage · High | A risk band lacks comparable cases or shows concentrated misses | Risk analytics | Report counts by arm and band. Hold expansion until the imbalance is understood. |
| R6 | Stale or missing scores · High | Missing inputs, incompatible version or scoring timeout | Engineering | Restore ordinary review, record fallback and preserve original assignment for analysis. |
| R7 | Misstated savings · High | Timer gaps or duplicate charges for extra reviews | Finance | Reconcile time records, rerun the model and withhold the investment recommendation. |
| R8 | Budget overrun · High | Committed plus forecast cost exceeds CNY 24,000 | Finance | Freeze new spending and assignments. Require a revised authorized plan. |
| R9 | Inconclusive quality estimate · High | Either arm lacks required escalation cases or intervals are too wide | Risk analytics | Hold expansion, report uncertainty and redesign sampling before any further test. |

**Review cadence** · Operations reviews incidents daily. Finance checks commitments before new work. The pilot lead records the final disposition of every open risk in week four.
