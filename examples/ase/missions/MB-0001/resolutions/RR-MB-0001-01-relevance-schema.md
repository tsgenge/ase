---
id: RR-MB-0001-01
title: Store relevance_score with flagged backfill
status: active
risk_tier: medium
triggered_by:
  - CRP-MB-0001-01
mission: MB-0001@1
decided_by: Alex, tech lead
approved_by: Alex, tech lead
decided: 2026-10-29
supersedes: none
superseded_by: none
---

# RR-MB-0001-01: Store relevance_score with flagged backfill

## 1. Decision outcome [core]

- **Decision:** Add a stored `relevance_score` with a phased rollout, a backfill behind a feature flag, and dual-read for one release.
- **Approved option:** Option A from CRP-MB-0001-01.
- **Scope of approval:** The catalog items table and the list query for `sort=relevance`. This does not approve changing the default sort, changing product weights, or enabling the backfill flag in production.

## 2. Rationale and trade-offs [core]

- **Why chosen:** The staging probe put on-read scoring outside the +5ms budget. The stored-score index probe fit the budget.
- **Key trade-offs accepted:** A migration and a temporary dual-read path, in exchange for a latency result that meets AC-5.
- **Rejected and why:** Option B (compute on read, with or without a cache) missed AC-5. A materialized view lost on staleness and operational cost for v1.

## 3. Constraints and follow-on rules [core]

- MUST: Dual-read for one release so rows with an empty `relevance_score` still return a score.
- MUST: Keep the backfill behind a feature flag that defaults off.
- SHOULD: Drop dual-read only after the score-population metrics are green.
- **Operational limits:** Index column order for stable ties is inside the envelope. Changing weights is not.

## 4. Approvals and authority [core]

| Name | Role / authority | Risk tier | Timestamp |
|---|---|---|---|
| Alex | Tech lead, decision-maker | medium | 2026-10-29 |

Accepted with "Accept RR-MB-0001-01. Set status active." The record was `draft` until that sentence.

## 5. Linked artifacts and evidence [core]

- **Triggering pack(s):** CRP-MB-0001-01
- **Evidence relied on:** CRP-MB-0001-01 evidence bundle. Probes under `bench/mb-0001/`.
- **Tool outputs:** `scripts/bench/catalog-list.sh` against the staging snapshot.

## 6. Roll-back into the system [core]

| Target | Change | Status |
|---|---|---|
| Mentorship Pack | none | none |
| Workflow Runbook | none | none |
| Mission Brief (active / template) | Record option A, add AC-4 for dual-read, bump to MB-0001@2 | applied (MB-0001@2) |

## 7. Supersession and history [extend]

- **Supersedes:** none
- **Superseded by:** none
- **Notes:** Still in force after merge. RR-MB-0001-02 accepts the delivery; it does not replace this schema decision.
