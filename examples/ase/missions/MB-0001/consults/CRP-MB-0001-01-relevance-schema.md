---
id: CRP-MB-0001-01
title: Relevance score storage
status: resolved
owner: Cursor Agent (Sam's session)
target_role: Tech lead (Alex)
risk_tier: medium
urgency: blocking
trigger: WR-catalog-default T-1
mission: MB-0001@1
continuity_pack: ase/missions/MB-0001/continuity/CP-MB-0001.md
resolution: RR-MB-0001-01
created: 2026-10-29
---

# CRP-MB-0001-01: Relevance score storage

## Decision statement

Add a stored `relevance_score` column with a phased backfill, or keep computing relevance on read?

## Minimal context

- **Relevant brief excerpts:** MB-0001@1 AC-5 (p95 within +5ms) and the must-escalate line for a new column or backfill. Default sort must not change.
- **Constraints:** Mobile clients already shipped, so the query param stays optional. About 2M rows. Weights are product-owned and are not part of this decision.
- **Impacted modules:** `db/migrations/`, `src/catalog/items-query.ts`, a new backfill job.

## Options and trade-offs

### Option A: Stored score, flagged backfill, dual-read

- **What:** Add `items.relevance_score`, index it, backfill behind a feature flag, and dual-read for one release so an empty score still computes.
- **Pros:** Meets the p95 budget on the index probe. Matches AC-2 once the score is populated.
- **Cons:** Schema change, backfill ops, and a temporary dual-read path.
- **Risk / cost / timeline:** Medium. Additive column. Migration dry-run plus a phased rollout inside this release window.
- **Blast radius:** Catalog list query and the items table. Billing untouched.
- **Rollback:** Flag off stops the backfill. Dual-read covers rows not yet scored. The column can stay unused.

### Option B: Compute on read, with a cache

- **What:** No schema change. Score from `created_at` and `purchase_count` per request, with a cache in front.
- **Pros:** No migration.
- **Cons:** The staging probe missed AC-5, including the cold-cache run.
- **Risk / cost / timeline:** Low schema risk, unacceptable latency risk.
- **Blast radius:** List-endpoint CPU on cache miss.
- **Rollback:** Revert the query change. No data migration to undo.

## Evidence bundle

| Evidence | Type | Result | Pointer |
|---|---|---|---|
| On-read, no cache | benchmark | p95 over the +5ms budget | `bench/mb-0001/bet-b-on-read.txt` |
| On-read, cached | benchmark | Cold cache still over budget | `bench/mb-0001/bet-b-cached.txt` |
| Stored-score index probe | benchmark | Within budget on the staging snapshot | `bench/mb-0001/bet-a-index-probe.txt` |
| Materialized view sketch | estimate | Staleness and refresh ops higher than option A for v1 | `bench/mb-0001/bet-c-matview.txt` |

## Blast radius and rollback

- **What can break:** List latency, and list order if dual-read is wrong while the backfill is partial.
- **Who is affected:** Storefront search results when `sort=relevance`. Omitted `sort` stays on the old plan.
- **Rollback plan:** Option A rolls back by turning the flag off and leaving dual-read in place. Option B rolls back by reverting the query.

## Recommendation and question

- **Recommended:** Option A, because the discriminating check failed for on-read scoring and the index probe fit AC-5.
- **Question:** Approve A with a phased rollout and backfill, or require B until the next release window?

## Follow-up

Alex in chat on 2026-10-29, “Decision on CRP-MB-0001-01: option A. Phased rollout, backfill behind flag, dual-read for one release. Record it.” The agent kept the request pending until Alex approved RR-MB-0001-01.
