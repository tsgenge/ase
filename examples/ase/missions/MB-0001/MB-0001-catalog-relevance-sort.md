---
id: MB-0001
title: Sort catalog items by relevance
version: 2
status: done
owner: Sam
approver: Sam
approved: 2026-10-28
risk_tier: medium
challenge_status: satisfied
mentorship: ase/missions/MB-0001/mentorship/MP-MB-0001.md
mentorship_packs:
  - MP-catalog-general@1
runbook: WR-catalog-default@1
mission_runbook: none
continuity_pack: ase/missions/MB-0001/continuity/CP-MB-0001.md
resolutions:
  - RR-MB-0001-01
created: 2026-10-28
---

# MB-0001: Sort catalog items by relevance

## 1. Goal and intent [core]

- **Objective:** Add optional `sort=relevance` to `GET /catalog/items` for the storefront search results page.
- **User value:** Search results can be ordered by a v1 relevance score (recency and purchase count) instead of only by creation time.
- **Non-goals:** Personalization. An ML ranker. Changing the response when `sort` is omitted. Changing relevance weights during this mission.
- **Non-negotiable constraints:** Default order stays `created_at` descending when `sort` is omitted. API shape is additive because mobile clients already shipped. p95 on the staging-sized list query stays within +5ms of the current endpoint. Billing schema and APIs are untouched.

## 2. Conceptual plan [core]

- **Strategy:** Settle the score's physical design with a discriminating latency probe before writing production code. Implement the chosen design behind a feature flag, with dual-read for one release, then prove the acceptance properties.
- **Checkpoints:**
  1. Probe on-read scoring and a stored-score shape against the staging snapshot. Do not treat a spike as production code.
  2. If the winner needs a new column or backfill, stop and consult the tech lead (`WR-catalog-default` T-1).
  3. Land migration and dual-read with the flag defaulting off, then the query param and scoring SQL, then the idempotent backfill job.
  4. Assemble the Merge-Readiness Pack. Merge only after the reviewer accepts it.
- **Slow-mode triggers / decision boundaries:** A new column, a backfill, or a locking migration. Any design whose staging p95 exceeds the budget. Any temptation to change weights or the default sort.

### Risk basis and challenge analysis [core]

- **Risk-tier basis:** `WR-catalog-default@1` classifies query behavior and an additive flagged column as medium; `MP-catalog-general@1#R-2` requires schema escalation. No high-risk destructive migration, public break, secret or billing change is in scope.

| Version | Challenger | Model | Counterargument, assumptions and evidence checked | Disposition / residual risk |
|---|---|---|---|---|
| 1 | Priya | n/a | A weak relevance proxy could harm search and grow into ranking infrastructure. Checked product-owned weights, keeping created-at order and deferring design until a latency probe. | Product accepted v1 proxy risk; personalization and ML excluded. AC-2 and AC-5 make the assumptions testable. |
| 2 | Alex | n/a | A stored column may be unnecessary operational risk versus on-read scoring. Checked both latency probes, cold-cache behavior, rollback and partially populated rows. | Stored score approved through CRP/RR; dual-read and flag-off rollout required. Residual staging backfill exercise stays open. |

## 3. Success criteria [core]

- **In scope:** Optional `sort=relevance`. Stored `relevance_score` maintained by dual-read and a flagged backfill. Stable ordering for equal scores.
- **Out of scope:** Making relevance the default. Exposing weights. Historical re-scoring beyond the one backfill.
- **Acceptance properties** (prefer properties and invariants over examples):
  - AC-1: When `sort` is omitted, the list order and payload match the pre-change contract fixture.
  - AC-2: When `sort=relevance`, order matches the scoring fixture (recency plus purchase count, weights as supplied by product).
  - AC-3: Equal scores order by `id` ascending, so pages are stable.
  - AC-4: With the backfill flag off, reads do not depend on the new column being populated. Dual-read stays in place for one release.
  - AC-5: Staging p95 for the list endpoint is within +5ms of the baseline captured for this mission.
- **Preconditions:** `MP-catalog-general` and `WR-catalog-default` active. Staging snapshot restorable. Product weights recorded in the scoring fixture, not invented by the agent.
- **Postconditions:** Migration applied. Flag default off in production until the rollout note in the Merge-Readiness Pack. Contract tests covering AC-1 through AC-3 are in CI.
- **Budgets** (latency, cost, time, tokens): p95 +5ms versus the current list endpoint on staging-sized data. Mission aimed at one release window. No token budget set.

## 4. Curated context [core]

- **Touch set:**
  - Files / modules: `src/catalog/items-query.ts`, `src/catalog/items-handler.ts`, `db/migrations/`, `test/items-list.contract.ts`, `scripts/bench/catalog-list.sh`.
  - Domains: Catalog, ranking.
  - Change classes: Query behavior, additive schema migration, flagged backfill.
- **Key files / modules:** `src/catalog/items-query.ts`, `src/catalog/items-handler.ts`.
- **Architectural boundaries:** Catalog schema only. Billing is out of the touch set.
- **Known gotchas:** About 2M rows. An unindexed sort will miss AC-5. App-memory sorting will not hold the cardinality.
- **Mentorship Packs in scope:** `ase/missions/MB-0001/mentorship/MP-MB-0001.md`, derived from `MP-catalog-general@1`.
- **Mentorship rules relied on:** `MP-catalog-general@1#R-2` (schema escalation), `#R-3` (default sort).
- **Workflow Runbook entry point:** `WR-catalog-default@1` entry gate, then S-1.
- **Examples to follow:** None at the time this brief was approved. This mission is the example.
- **Data model notes:** `items.created_at`, `items.purchase_count`. Version 2 adds `items.relevance_score`, written by dual-read and the flagged backfill. See RR-MB-0001-01.
- **Resuming from:** `ase/missions/MB-0001/continuity/CP-MB-0001.md`

## 5. Implementation guidance [extend]

- **Preferred patterns:** Feature flag for the backfill. Dual-read for one release. B-tree supporting stable ties, chosen inside the envelope after RR-MB-0001-01.
- **Areas to avoid:** Computing relevance only on read. Materialized views refreshed out of band. Sorting the full list in application memory.
- **Do-not-touch APIs:** Billing. The omitted-`sort` response.
- **Compatibility constraints:** `sort=relevance` is optional. Unknown `sort` values keep today's error behavior.
- **Security constraints:** No production rows in fixtures or packs. No secrets in logs.

## 6. Validation plan and evidence obligation [core]

| Acceptance property | Check method | Required evidence |
|---|---|---|
| AC-1 | Contract test, omitted `sort` | C-5 pass, fixture pointer |
| AC-2 | Contract test against the scoring fixture | C-5 pass |
| AC-3 | Contract test, tied scores | C-5 pass |
| AC-4 | Tests with the backfill flag off; migration dry-run | C-2 and C-4 |
| AC-5 | `scripts/bench/catalog-list.sh` on the staging snapshot | Bench pointer in the MRP |

- **Required checks / test tiers:** `WR-catalog-default` C-1, C-2, C-3, C-4, C-5.

## 7. Autonomy envelope [core]

- **Allowed decisions:** Add the optional query param. Add indexes on columns the approved design already stores. Choose index column order for stable ties. Implement inside the seams in the Continuity Pack.
- **Must escalate** (decision → target role):
  - New column or backfill → Alex (tech lead), trigger `WR-catalog-default` T-1
  - Changing relevance weights or the default sort → Alex, and Priya for the weights
- **Forbidden actions:** Breaking the omitted-`sort` contract. Touching billing. Enabling relevance as the default sort. Retuning weights during implementation.
- **Stop conditions:** Staging p95 over budget. A migration that cannot dry-run. Any `T-n` condition.
- **Consult triggers:** `WR-catalog-default` T-1, T-2, T-5.
- **Acceptable risk thresholds:** Medium. Additive column behind a flag is in bounds only after RR-MB-0001-01. A locking migration is not.

## 8. Version management [core]

Clarifications land as deltas linked to a Resolution Record. This file is the rolled-up canonical brief.

| Version | Date | Change | Author | Model | Resolution Record |
|---|---|---|---|---|---|
| 1 | 2026-10-28 | Initial brief. Relevance v1 defined as recency plus purchase count. Schema left undecided pending a probe. | Cursor Agent | unknown | — |
| 1 | 2026-10-28 | Sam approved the brief and mentorship selection after Priya's challenge. | Sam | n/a | — |
| 1 | 2026-10-28 | Sam ordered execution. Brief active. | Sam | n/a | — |
| 2 | 2026-10-29 | Stored `relevance_score`, phased backfill behind a flag, dual-read for one release. AC-4 added; Alex challenged v2. | Cursor Agent | unknown | RR-MB-0001-01 |
| 2 | 2026-11-02 | Alex accepted `7f3c21a` after verification. Mission `done`. https://example.org/catalog-api/pull/42 | Alex | n/a | RR-MB-0001-02 |
