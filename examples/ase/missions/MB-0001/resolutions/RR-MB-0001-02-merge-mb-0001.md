---
id: RR-MB-0001-02
title: Accept merge of catalog relevance sort
status: active
risk_tier: medium
triggered_by:
  - MRP-MB-0001
mission: MB-0001@2
decided_by: Alex, tech lead
approved_by: Alex, tech lead
decided: 2026-11-02
supersedes: none
superseded_by: none
---

# RR-MB-0001-02: Accept merge of catalog relevance sort

## 1. Decision outcome [core]

- **Decision:** Accept the merge of MB-0001 under the dual-read constraint already recorded in RR-MB-0001-01.
- **Approved option:** accept
- **Scope of approval:** The change set at `7f3c21a` covered by MRP-MB-0001, including the contract test added after review. This does not approve enabling the backfill flag in production or removing dual-read.

## 2. Rationale and trade-offs [core]

- **Why chosen:** AC-1 through AC-5 are `pass`. The schema path matches RR-MB-0001-01. The missing tie-break contract test was added before accept.
- **Key trade-offs accepted:** Integration-ready still depends on exercising the backfill flag on staging. That is rollout work, not a reason to reject the merge.
- **Rejected and why:** Accepting before the tie-break and flag-off countercase was resolved would leave AC-3/4 under-proven. The final evidence at `7f3c21a` resolved that objection; the staging flag exercise remains outside merge approval.

## 3. Constraints and follow-on rules [core]

- MUST: Ship with the backfill flag defaulting off and dual-read still in place.
- SHOULD: Attach a discriminating staging latency probe to future T-1 consults that change ranking storage.
- **Operational limits:** Do not treat this accept as permission to make `sort=relevance` the default.

## 4. Approvals and authority [core]

| Name | Role / authority | Risk tier | Timestamp |
|---|---|---|---|
| Alex | Tech lead, merge judgment | medium | 2026-11-02 |

Alex in review, 2026-11-02, “Accept MRP-MB-0001 with the dual-read constraint from RR-MB-0001-01. Record merge judgment.”

Alex after reviewing the draft, “Approve RR-MB-0001-02 for the reviewed revision 7f3c21a.”

## 5. Linked artifacts and evidence [core]

- **Triggering pack(s):** MRP-MB-0001. Also relies on RR-MB-0001-01.
- **Evidence relied on:** MRP-MB-0001 scope-to-proof map and verification bundle, including the tie-break contract test added during review.
- **Tool outputs:** CI for C-1 through C-5. `bench/mb-0001/final-p95.txt`.

## 6. Roll-back into the system [core]

| Target | Change | Status |
|---|---|---|
| Mentorship Pack | Preference: before a schema-affecting ranking change, run a discriminating latency probe on staging-sized data and attach it to the CRP or MRP | applied (MP-catalog-general@2) |
| Workflow Runbook | Exploration policy: T-1 CRPs for those changes must attach that probe | applied (WR-catalog-default@2) |
| Mission Brief (active / template) | none. MB-0001 set to `status: done` without a further version bump | none |

## 7. Supersession and history [extend]

- **Supersedes:** none
- **Superseded by:** none
- **Notes:** Does not supersede RR-MB-0001-01. Both stay `active`.
