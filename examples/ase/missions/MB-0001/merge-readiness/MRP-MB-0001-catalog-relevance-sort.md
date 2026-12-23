---
id: MRP-MB-0001
title: Catalog relevance sort
mission: MB-0001@2
runbook: WR-catalog-default@1
mission_runbook: none
mentorship: MP-MB-0001@1
mentorship_packs:
  - MP-catalog-general@1
resolutions:
  - RR-MB-0001-01
readiness: merge-ready
branch: mb-0001/relevance-impl
reviewed_commit: 7f3c21a
pr: https://example.org/catalog-api/pull/42
risk_tier: medium
challenge_status: satisfied
created: 2026-11-02
review_outcome: accepted
review_resolution: RR-MB-0001-02
---

# MRP-MB-0001: Catalog relevance sort

## Summary [core]

Merge-ready. AC-1 through AC-5 are `pass` after the tie-break contract test landed. Alex satisfied the medium-risk Case Against Merge at `7f3c21a`. Open operational risk: backfill flag stays off until staging exercise. No further product decision. Reviewer accepted via RR-MB-0001-02. Integration-ready is the rollout note, not a merge blocker.

## Review history [core]

| Reviewed commit | Reviewer | Date | Judgment | Resolution Record | Blocker or disposition |
|---|---|---|---|---|---|
| 7f3c21a | Alex | 2026-11-02 | accept | RR-MB-0001-02 | Gates passed and mission closed |

## 1. Scope-to-proof map [core]

| Acceptance property | Check | Evidence | Status |
|---|---|---|---|
| AC-1 Omitted sort preserves order and payload | C-5 omitted-`sort` contract | `test/items-list.contract.ts` | pass |
| AC-2 Relevance follows the scoring fixture | C-5 scoring fixture | `test/items-list.contract.ts` | pass |
| AC-3 Tied scores ordered by ascending ID | C-5 tied-score contract | `test/items-list.contract.ts` | pass |
| AC-4 Flag-off reads work without populated scores, dual-read for one release | C-2 flag-off tests, C-4 dry-run | `test/items-relevance-flag.test.ts`, migration dry-run log | pass |
| AC-5 Staging p95 within +5ms of baseline | Staging p95 script | `bench/mb-0001/final-p95.txt` | pass |

## 2. Verification bundle [core]

| Check | Command | Result | Output |
|---|---|---|---|
| C-1 | `npm run lint` | pass | CI lint job on `mb-0001/relevance-impl` |
| C-2 | `npm test` | pass | CI test job |
| C-3 | `npm run scan:secrets` | pass | CI secret scan |
| C-4 | `npm run db:migrate:dry` | pass | CI migration dry-run |
| C-5 | `npm test -- items-list.contract` | pass | CI, includes the tie-break case added in review |

- **New tests added:** Scoring fixture contract, omitted-`sort` contract, tie-break contract, flag-off dual-read test.
- **Edge and failure cases covered:** Unknown `sort` value unchanged. Empty `relevance_score` still scores via dual-read. Tied scores order by `id`.
- **Property-style checks:** Omitted `sort` response equals the pre-change fixture.
- **Relevant logs:** CI run for the reviewed revision. Bench log at `bench/mb-0001/final-p95.txt`.

## 3. Engineering hygiene evidence [core]

- **Lint / static analysis:** C-1 and C-3 pass.
- **Complexity signals:** Dual-read is a single branch in the list query, flagged off for the backfill job only.
- **Change coherence** (touch set matches scope): `db/migrations/`, `src/catalog/items-query.ts`, `src/catalog/items-handler.ts`, backfill job, and the tests above. Billing untouched.
- **Style adherence:** Matches the catalog query module. No new runtime dependency.

## 4. Rationale and trade-offs [core]

- **What was done:** Optional `sort=relevance`, stored `relevance_score`, B-tree on `(relevance_score, id)`, dual-read, flagged backfill.
- **Why this approach:** RR-MB-0001-01. The index probe met AC-5. On-read scoring did not.
- **Alternatives considered and why rejected:** See the exploration archive. Losers were discarded. The winning spike was rewritten as the migration and query that this pack covers.

### Case Against Merge [core]

| Reviewed commit | Challenger | Model | Counterargument, missing ACs and evidence checked | Disposition / residual risk |
|---|---|---|---|---|
| 7f3c21a | Alex | n/a | The strongest merge objection was incorrect ordering for tied or unscored rows despite green aggregate tests. Checked AC-1/3/4, flag-off reads, migration dry-run and the explicit tie-break fixture. | Tie-break test added and C-1–C-5 rerun at this commit. Accept with flag off and dual-read retained; staging exercise remains rollout work. |

## 5. Plan ledger [extend]

| Conceptual plan checkpoint | Executed | Divergence | Rationale / RR |
|---|---|---|---|
| Probe before production code | yes | none | Exploration archive |
| Consult before a new column | yes | none | CRP-MB-0001-01, RR-MB-0001-01 |
| Migration and dual-read, flag off | yes | none | Stream 1 |
| Query param and scoring SQL | yes | Index column order `(relevance_score, id)` | within envelope, Continuity Pack |
| Idempotent backfill job | yes | none | Stream 3 |
| Merge-Readiness Pack | yes | Tie-break contract test added during review | This pack, section 2 |

## 6. Exploration archive [extend]

| Experiment / approach | Outcome | Key measurement | Pointer |
|---|---|---|---|
| Stored score index probe | Selected | p95 within +5ms | `bench/mb-0001/bet-a-index-probe.txt` |
| On-read, no cache | Rejected | Over budget | `bench/mb-0001/bet-b-on-read.txt` |
| On-read, cached | Rejected | Cold cache over budget | `bench/mb-0001/bet-b-cached.txt` |
| Async materialized view | Rejected | Staleness and ops cost | `bench/mb-0001/bet-c-matview.txt` |
| In-memory page sort | Rejected | Unbounded on 2M rows | `bench/mb-0001/dead-app-memory.txt` |

## 7. Machine-readable manifest [extend]

```yaml
evidence:
  - id: E-1
    type: test-run
    pointer: ci://mb-0001/relevance-impl/c-1-c-5
    access: internal
  - id: E-2
    type: benchmark
    pointer: bench/mb-0001/final-p95.txt
    access: internal
  - id: E-3
    type: exploration
    pointer: bench/mb-0001/
    access: internal
  - id: E-4
    type: log
    pointer: ci://mb-0001/relevance-impl/migrate-dry
    access: internal
```

## 8. Audit trail [extend]

- **Mission Brief:** MB-0001@2
- **Workflow Runbook:** WR-catalog-default@1 during execution. WR-catalog-default@2 applied afterward by RR-MB-0001-02.
- **Mentorship Packs:** MP-catalog-general@1 during execution. MP-catalog-general@2 applied afterward by RR-MB-0001-02.
- **Resolution Records:** RR-MB-0001-01. Merge judgment is RR-MB-0001-02.
- **Consultation Request Packs raised:** CRP-MB-0001-01, resolved by RR-MB-0001-01.
- **Key tool outputs / logs / traces:** Manifest E-1 through E-4.

## 9. Risk and rollout plan [core]

- **Blast radius:** `GET /catalog/items` when `sort=relevance`. Omitted `sort` is covered by AC-1.
- **Backward compatibility:** Query param is optional. Default order unchanged.
- **Rollout steps:** Merge with the backfill flag off. Exercise the flag on staging. Enable in production only after that exercise. Dual-read stays for one release.
- **Rollback plan:** Turn the flag off. Dual-read covers unscored rows. Revert the query param if AC-1 ever fails.
- **Open risks:** Staging flag exercise is not done yet. Removing dual-read early would break unscored rows.

## 10. Compliance, access, and retention notes [extend]

- **Access control / redaction:** Bench inputs are the staging snapshot. Packs do not contain production rows.
- **Data-handling constraints:** No customer payloads in the exploration archive.
- **Retention expectations:** Keep the mission packs with the repo. Bench files follow the repo's existing log retention.

## 11. Integration readiness and timing [extend]

- **Dependencies:** Product weights already captured in the scoring fixture. No mobile release required, because the param is optional.
- **Compatibility notes:** Unknown `sort` values keep the previous error behavior.
- **Recommended sequencing:** Deploy migration and dual-read first. Run the flagged backfill second. Do not flip the default sort in this change.
- **Flags:** Backfill flag, default off.

## 12. Revision history [core]

| Reviewed commit | Date | Pack change | Author | Model |
|---|---|---|---|---|
| 7f3c21a | 2026-11-02 | Assembled evidence, added tie-break proof and refreshed after challenge | Cursor Agent | unknown |
