---
id: MP-catalog-general
title: Catalog API — how we build here
scope: cross-cutting
applies_to: all
summary: Catalog API system map, default-sort and schema invariants, governance, secrets, and risk tiers.
parent: none
version: 2
status: active
owner: Alex
---

# MP-catalog-general: Catalog API — how we build here

Rules are tagged `[invariant]` (must hold) or `[preference]` (guides trade-offs). Every rule has an ID (`R-n`) that is stable across versions; never reuse a retired ID. Cite a rule as `MP-catalog-general@<version>#R-n` and a section as `MP-catalog-general@<version>§n`.

## 1. Map [core]

- **System overview:** `catalog-api` serves the storefront catalog. The list endpoint is `GET /catalog/items`. Default order is `created_at` descending when `sort` is omitted.
- **Domain notes:** About 2M item rows. Relevance v1 is a weighted blend of recency and purchase count. Weights are product-owned. Personalization and a learned ranker are out of scope.
- **Architecture map / key modules and boundaries:** HTTP handlers in `src/catalog/`, query layer in `src/catalog/items-query.ts`, migrations in `db/migrations/`. Billing is a separate service and a separate schema. Do not cross that boundary from catalog work.
- **UI surfaces:** Storefront search results page. Mobile clients shipped against the current query-param shape; new params must be optional.
- **Tech stack:** Node, Postgres. CI is `.github/workflows/ci.yml`.
- **Agent role here:** Draft and execute catalog changes inside an approved Mission Brief. Escalate schema changes and anything outside the brief's envelope. Do not invent product weights or API defaults.

## 2. Engineering intent [core]

- **Goals:** List and filter stay correct under load. New sort modes are additive. Default behavior when a new param is omitted stays identical.
- **Non-functional priorities** (ordered): correctness of the default sort, then p95 latency, then operability of backfills, then code elegance.
- **Design rationale pointers:** `ase/missions/MB-0001/resolutions/RR-MB-0001-01-relevance-schema.md` for why relevance v1 is a stored score with dual-read.
- **De-scoped areas:** Personalization, ML ranking, billing, comment-rewrite style nits.
- **Do-not-touch boundaries:** Billing schema, billing APIs, and the default `created_at` ordering when `sort` is absent.

| ID | Rule | Priority | Enforced via |
|---|---|---|---|
| R-1 | No secrets in logs or error payloads | [invariant] | WR-catalog-default C-3 |
| R-2 | Schema changes and data migrations escalate to the tech lead before execution | [invariant] | WR-catalog-default T-1 |
| R-3 | Default list order stays `created_at` when `sort` is omitted | [invariant] | Mission Brief acceptance properties; contract tests |
| R-4 | At most 3 parallel agent streams on one mission | [preference] | WR-catalog-default exploration and decomposition sections |
| R-5 | Before a schema-affecting ranking change, run a discriminating latency probe on staging-sized data and attach the results to the CRP or MRP | [preference] | WR-catalog-default exploration policy; evidence required on T-1 CRPs |

## 3. Operating playbook [core]

- **Setup:** `npm ci`. Postgres via the repo docker compose file. Staging-sized snapshot is restored with `npm run db:restore:staging`.
- **Build and run:** `npm run dev` for the API. Migrations via `npm run db:migrate`.
- **Testing expectations:** Unit tests and contract tests for `GET /catalog/items`. A ranking change needs a fixture for the scoring rule and a contract test that the omitted-`sort` response is unchanged.
- **Debugging practices:** Use `EXPLAIN` on the list query and the staging p95 script under `scripts/bench/catalog-list.sh`. Do not paste production rows into packs.
- **CI and release flow:** Pull request required. CI runs lint, unit tests, and the migration dry-run. High-risk changes need a human reviewer with authority for the area.
- **Conventions:** Feature flags for backfills. Phased rollout for new columns that are read on the request path.
- **Patterns and examples:** `ase/missions/MB-0001/` is the worked example for a sort-mode change that needed a schema consult.

## 4. Context engineering rules [extend]

- **Context budget:** Load the mission's Mentorship Pack, its Workflow Runbook, the active Mission Brief, its Continuity Pack, and Resolution Records listed on the brief. Load schema files and the list-query module on demand.
- **Mission pack carry-over:** R-1, R-2, R-3, the do-not-touch boundaries in §2, and all of §5.
- **Priority semantics:** invariant over preference; narrower scope over broader scope.
- **Retrieval rules:** Mission Brief and Resolution Records override chat. Postgres migrations in `db/migrations/` are the schema source of truth. Wiki pages are not.
- **Quarantine policy:** Do not load generated clients, `node_modules`, or old design docs that predate the `sort` query param.
- **Compaction visibility rules:** Decisions, dead ends, and RR IDs survive compaction in the Continuity Pack. Benchmark numbers survive as pointers, not pasted dumps.
- **Contradiction handling:** Invariant wins. If two invariants conflict, raise a Consultation Request Pack. Do not pick silently.

## 5. Governance and safety [core]

- **Owners** (area → owner/role): Catalog API → Alex (tech lead). Mission execution → Sam. Relevance weights → Priya (product).
- **Approval thresholds / risk tiers:** As defined in `WR-catalog-default`. Medium and high Resolution Records need the decision-maker to accept the record before `status: active`.
- **Consult protocol:** Consultation Request Packs for `T-n` go to the target role on the trigger. Schema consults go to Alex and are blocking.
- **Resolution Record authorship policy:** Low: agent records the human's decision and names them. Medium: agent drafts, decision-maker accepts before `active`. High: agent drafts, named approver for the area signs off.
- **Secrets handling:** No secrets in logs, fixtures, packs, or chat transcripts. Use the existing secret store.
- **Risky operations:** Production backfills, locking migrations, and changes to the public list response when `sort` is omitted.
- **Required evidence for sensitive changes:** Migration dry-run, contract tests, and a staging latency probe when the change affects ranking and schema.

## 6. Lifecycle and references [extend]

- **Precedence:** This pack is the repo cross-cutting pack. A domain, folder, or change-class pack may add or tighten rules. It may relax an invariant only when a Resolution Record says so.
- **Deprecations:** None.
- **Retirement rules:** Deprecate in a changelog row before retiring. Do not delete invariants that a runbook gate still cites.
- **References:** `ase/runbooks/WR-catalog-default.md`, `AGENTS.md` (pointer only; this pack is canonical).

## Changelog

| Version | Date | Change | Source (RR / review link) | Approved by |
|---|---|---|---|---|
| 1 | 2026-10-27 | Initial pack mined from AGENTS.md, .cursor/rules, CONTRIBUTING.md, and CI. Dropped the comment-rewrite preference. | Scenario 1 bootstrap | Alex |
| 2 | 2026-11-02 | Preference: discriminating latency probe on staging-sized data before schema-affecting ranking changes; attach results to the CRP or MRP. | RR-MB-0001-02 | Alex |
