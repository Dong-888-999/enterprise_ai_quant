# Appendix A | Assisted review queue

**Status** · Proposed feature for a four-week shadow test. The existing Streamlit app models costs. The queue described here has not been deployed.

**User story** · As a credit analyst, I want to locate records that need attention quickly and record an independent escalation decision without changing a customer outcome.

## Workflow

1. A coordinator loads approved, pseudonymous closed cases and hides the original outcomes.
2. The assignment service matches cases by risk band and complexity, then randomizes within pairs. Reviewers see each case once.
3. The control queue uses ordinary order. The assisted queue shows priority and up to three contributing features. Each feature opens its supporting record.
4. The analyst verifies evidence, completes the shared checklist and records an escalation or a reason for disagreement.
5. A separate assessor sees the source record and rubric without the assignment or suggested priority. The analysis joins adjudicated labels after review.

## Acceptance tests

| ID | Given | Expected behavior |
|---|---|---|
| A1 | A reviewer opens an assisted case | Show priority, model version and evidence links. Hide the original outcome. |
| A2 | A reviewer opens a control case | Show the same checklist without priority or model explanations. |
| A3 | The scoring service times out or returns an invalid version | Restore ordinary order, keep the case visible and log fallback without changing allocation. |
| A4 | A reviewer disagrees | Accept an override with a reason code. Preserve the original suggestion. |
| A5 | A client attempts a live write | Deny the request, log the incident and pause assignments. |
| A6 | A reviewer pauses or resumes | Exclude idle intervals, record active seconds and log extra checks separately. |
| A7 | A required field is absent | Flag the record as incomplete. Never silently substitute zero minutes or a successful review. |
| A8 | A blinded assessor opens a case | Hide assignment, priority, analyst choice and original outcome until the reference label is locked. |

## Measurement contract

Each record carries a pseudonymous case key, pair ID, reviewer key, assigned arm, risk band, model version, active seconds, extra check seconds, fallback flag, analyst escalation, adjudicated escalation and critical flag. Store event timestamps in UTC. Restrict the join key to the study coordinator. Exclude raw applicant identifiers and free text from analytics exports.

Operations reconciles unique assignments to completed, incomplete and pending cases. Report missingness by arm. Compare time by original allocation, retaining fallbacks. Risk calculates missed escalations among adjudicated mandatory cases. A zero denominator blocks a decision.

## Release boundary

No automatic approval, rejection, pricing, customer contact or changes to the live queue. Engineering must demonstrate rollback and access revocation before first use. The [investment memo](../AI_Product_Investment_Memo.md) defines the expansion criteria.
