# Should we fund a credit review pilot?

**Decision requested** · Authorize up to CNY 24,000 for a four-week internal shadow test, conditional on staffing and data approval. Reserve any production decision for a separate review.

## 1. Project Context

A credit operations manager has a limited number of review hours each week. Sending every flagged application to an analyst can delay decisions for applicants who would repay. Reviewing too few cases can leave the team exposed to avoidable losses.

The funding decision concerns a four-week shadow pilot. An existing XGBoost prototype ranks applications by estimated default risk, and SHAP highlights the inputs that contributed most to each score. Analysts would see a suggested review order and a short explanation. The current approval process would remain in force throughout the pilot.

## 2. Problem Definition

Moving a difficult file to the front of a queue changes who waits. It saves analyst time only if the reviewer can locate relevant evidence faster or avoid repeated work. The pilot must measure both time spent and missed escalation requirements. A shorter queue alone would leave the second question unanswered.

Historical ranking performance cannot tell operations how many minutes an analyst will save. The proposed test isolates that uncertainty before any change to customer treatment.

## 3. Proposed AI Product or System

Replay closed, authorized cases in a separate workspace. Hide the original outcome. In the assisted view, show a suggested priority, up to three feature contributions and a link to the corresponding evidence. Keep every case accessible. Let the analyst disagree and record why.

Use the existing queue order in the control view. Both views require the same checklist and escalation decision. If scoring fails, restore the ordinary queue and count the fallback in the assisted group. The [feature specification](reports/prd_feature_spec.md) defines acceptance tests.

## 4. Cost-Benefit Analysis

All amounts below are planning assumptions in CNY for one four-week period. The simulator (`app/streamlit_app.py`) values time that operations can reassign. Existing staff must be available for the replay. Finance must price any displaced work before approval.

| Component | Assumption | Value |
|---|---|---:|
| Setup | Integration, controls and test design | 18,000 |
| Scoring | 10,000 applications at 0.40 each | 4,000 |
| Incremental checks | 200 checks at 5 minutes and 120 per hour | 2,000 |
| Total incremental cost | Sum of the three items | 24,000 |
| Reusable capacity | 10,000 × 2 minutes ÷ 60 × 120 × 60% | 24,000 |

At two minutes saved, 333.3 gross hours yield 200 reusable hours. The manager must identify work that can absorb those hours. Time the ordinary review separately from extra checks to avoid charging for them twice.

| Minutes saved per application | Capacity value | Net value | Scenario ROI |
|---:|---:|---:|---:|
| 1 | 12,000 | −12,000 | −50% |
| 2 | 24,000 | 0 | 0% |
| 3 | 36,000 | 12,000 | 50% |

Break-even minutes equal total cost × 60 divided by volume, hourly cost and reusable share. At 40% reuse, break-even rises to three minutes. At 5,000 applications, keeping 200 extra checks fixed, cost falls to 22,000 but break-even rises to 3.67 minutes.

The table describes hypothetical use at full volume. Shadow reviews generate no booked savings. Count incremental replay labor, adjudication and displaced work against the cap if they require extra resources. The base budget has no headroom. Reprice or defer if those costs cannot be absorbed. No value is assigned to avoided defaults or changes in approval rates.

## 5. Risk, Governance, and Failure Modes

Credit Risk owns the escalation rubric. Operations owns staffing and fallback. Engineering must demonstrate that the workspace cannot write to a live decision system. Restrict access to approved fields, log pseudonymous case references and remove case-level data after the approved retention period.

A model contribution describes a score. Reviewers must verify the underlying record before escalating. Pause the test after a critical miss, suspected data exposure or any attempted live write. Record the incident and require written clearance from the responsible owner. See the [risk register](reports/risk_register.md) and [sourcing assessment](reports/build_vs_buy.md).

## 6. KPIs and Pilot Plan

Use matched pairs of historical cases by complexity and risk band. Randomly allocate one case in each pair to each view. Balance reviewers across views and shifts. Each case appears once. A blinded senior reviewer applies the frozen rubric to both arms using preassigned audit capacity. Resolve disputed labels before revealing the arm. Record counts, incomplete cases and fallbacks by assignment.

| KPI | Measurement | Proposed gate for a larger test |
|---|---|---|
| Active review time | Mean minutes in control minus mean minutes in assisted review, excluding separately priced checks | Exceed recalculated break-even, initially 2.00 minutes per case |
| Missed escalation rate | Missed mandatory escalations divided by all cases requiring escalation in each arm | Assisted minus control at most +0.5 percentage points, with no critical miss |

Report both denominators, paired time differences and uncertainty with reviewer dependence in mind. Require the lower confidence bound for savings to exceed break-even and the upper bound for the rate difference to stay within tolerance, using prespecified 95% intervals. If either arm has zero cases requiring escalation, reviewer counts are inadequate, or intervals cannot support a decision, hold expansion. These thresholds are proposed operating choices.

| Week | Owner | Deliverable |
|---|---|---|
| 1 | Risk and Finance | Freeze rubric, analysis plan, staffing, feasible sample size, costs and access list. Demonstrate isolation. |
| 2 | Operations | Randomize matched cases, start replay and reconcile timers against a manual sample. |
| 3 | Risk | Audit escalations blind to assignment, check subgroup coverage and review incidents daily. |
| 4 | Product and Finance | Lock data, report both KPIs, rerun economics with measured inputs and document the decision. |

Stop new cases if committed plus forecast spend exceeds CNY 24,000. Hold expansion if either KPI fails, uncertainty remains material or any safety incident is unresolved. Passing both gates permits a request for a larger controlled test only.

## 7. Executive Summary

Credit reviewers face limited capacity and the risk of missing cases that need escalation. A four-week shadow test can measure whether guided review frees enough usable time to cover its cost while preserving review quality. Approve the capped test only after confirming staff availability and data isolation, then require both decision gates before expanding.
