---
id: WR-catalog-default
title: Catalog API default agent workflow
version: 2
status: active
owner: Sam
applies_to: catalog-api
risk_tiers:
  low: Docs, tests, or internal refactors with no schema change and no public response change.
  medium: Query behavior, indexes, feature flags, or an additive column behind a flag.
  high: Destructive or locking migrations, public API breaks, secrets, or billing.
---

# WR-catalog-default: Catalog API default agent workflow

## 1. Entry gate [core]

- [x] Mission Brief active (`status: active`) and current required challenge satisfied
- [x] Listed Mentorship Packs and Resolution Records loaded
- [x] On resume, CP open, affected path unblocked and execution authority checked for each queued RR being applied
- [x] Environment ready: `npm ci`
- [x] Baseline checks green on the agreed base revision: `npm test && npm run lint`

## 2. Stages and gates [core]

| Stage | Checkpoint | Gate type | Stop rule | Required outputs |
|---|---|---|---|---|
| S-1 Understand | Brief loaded, envelope restated, open questions empty or accepted | human | Stop if any `OPEN:` remains and the human has not accepted it | Mission Brief `active` |
| S-2 Explore | Discriminating check defined before bets, when the policy applies | agentic | Stop at 3 bets or when the check has selected a winner | Evidence pointers in the Continuity Pack |
| S-3 Implement | Streams stay inside allowed surface area | agentic | Stop on a `T-n` hit or an envelope breach | Continuity Pack at each reset |
| S-4 Verify | Applicable S-4 checks in section 3 green | deterministic | Stop on a failing required check | Command, result, and output path recorded |
| S-5 Deliver | Merge-Readiness Pack assembled | human | Hold acceptance until section 8 and delivery gates pass | Merge-Readiness Pack |

## 3. Deterministic checks [core]

| ID | Check | Command | Required at stage |
|---|---|---|---|
| C-1 | Lint | `npm run lint` | S-4, S-5 |
| C-2 | Unit and contract tests | `npm test` | S-4, S-5 |
| C-3 | Secret scan | `npm run scan:secrets` | S-5 |
| C-4 | Migration dry-run | `npm run db:migrate:dry` | S-5 when a migration is in the touch set |
| C-5 | List-endpoint contract tests | `npm test -- items-list.contract` | S-4 and S-5 when `GET /catalog/items` behavior changes |

C-1 and C-2 are wired in `.github/workflows/ci.yml`. C-3, C-4, and C-5 run in CI when the relevant paths change. Consult triggers are agent-enforced; they are not CI jobs.

## 4. Exploration policy [extend]

- **Alternatives required:** For medium or high risk, at most 3 disposable bets. One bet must argue against the leading option. Skip bets only when the Mission Brief already fixes the approach.
- **Comparison criteria:** Define the discriminating check before generating options. For ranking changes, include p95 on a staging-sized snapshot and the default-sort contract test.
- **Decision rule:** The check selects a winner or a hybrid. Record the decision and the evidence pointers. If the winner needs a `T-n` action, raise a Consultation Request Pack and attach the probe results. Discard losing spikes. Rewrite a winning spike under normal acceptance criteria before it becomes production code.
- **T-1 evidence:** A Consultation Request Pack for a schema-affecting ranking change must point at the discriminating latency probe. This landed in version 2 from RR-MB-0001-02.

## 5. Decomposition and ownership protocol [extend]

- **How work is split:** By seam (migration, query, job), not by a to-do list. Cap active streams at 3.
- **Ownership boundaries:** Each stream has an allowed surface area, interface constraints, an acceptance target, and a verification command.
- **Interface expectations:** Streams do not edit the same files. The parent branch holds the Mission Brief, Resolution Records, and the Continuity Pack before streams are cut.
- **Handoff rules:** Commit pack updates on the parent branch before cutting stream branches. One owner updates the Continuity Pack on the parent after each stream merge. Stream agents commit only to their own branches.

## 6. Escalation triggers [core]

| ID | Condition | Target role | Risk tier | Urgency |
|---|---|---|---|---|
| T-1 | Schema or data migration | Tech lead (Alex) | medium for an additive column behind a flag; high for a locking or destructive migration | blocking |
| T-2 | Public response change when `sort` is omitted, or any other backward-incompatible API change | Tech lead (Alex) | high | blocking |
| T-3 | Security-relevant change or a new secret | Tech lead (Alex) | high | blocking |
| T-4 | New runtime dependency | Tech lead (Alex) | medium | soon |
| T-5 | Divergence from the conceptual plan that changes scope, touched boundaries, or a public interface | Mission owner | medium | blocking |

Routing metadata required on every Consultation Request Pack: `id`, `owner`, `target_role`, `risk_tier`, `urgency`, `status`, `trigger`, `mission`.

## 7. Required outputs [core]

| Output | When | Required fields |
|---|---|---|
| Continuity Pack | Every reset point | all [core] |
| Consultation Request Pack | On any T-n | all |
| Merge-Readiness Pack | S-5 | [core], plan ledger, exploration archive |
| Resolution Record | Each consult and merge decision | all [core] |

## 8. Layered readiness and integration scheduling [core]

Start at `incomplete`. Each higher level requires all earlier ones.

| Level | `readiness` token | Definition (testable) |
|---|---|---|
| Code complete | `code-complete` | Implementation matches the brief and the stream acceptance targets. Required tests exist. |
| Merge-ready | `merge-ready` | Applicable checks in section 3 pass. Every AC passes or has an active RR deferring a `partial` or `not verified` result. Both CP queues are empty, divergences approved and reviewer acceptance recorded in an active RR. |
| Integration-ready | `integration-ready` | Staging migration dry-run and the feature-flag backfill have been exercised. Dual-read behavior matches RR-MB-0001-01 when that constraint applies. |
| Right time to land | `right-time-to-land` | Mobile client window allows the API shape. On-call has the flag and the rollback note. |

- **Sequencing / timing rules:** Land the migration and dual-read before enabling the backfill flag. Do not enable `sort=relevance` as the default.

## 9. Plan ledger and divergence rules [extend]

- The executed plan and divergence map are captured in the Merge-Readiness Pack.
- **Divergences requiring approval:** Any schema choice, any change to the default sort, any expansion of the touch set into billing, and any checkpoint skipped. An index that fits an already-approved column may be recorded as `within envelope` on the Continuity Pack.

## 10. Commands and triggers [extend]

| Name | Kind | Fires when | Does | Accessible to | Wired in |
|---|---|---|---|---|---|
| ci-lint-test | deterministic | Pull request | Runs C-1 and C-2 | both | CI |
| ci-migrate-dry | deterministic | Pull request touches `db/migrations/` | Runs C-4 | both | CI |
| t-1-schema | agentic | Agent proposes a migration | Requires CRP before the migration is written | agent-only | skill |

## 11. Traceability and explainability [extend]

- **What is logged when a gate or trigger runs:** Check ID, command, exit code, and the path to the captured output.
- **Where logs and traces live:** CI logs for C-1–C-5. Mission-local pointers under `bench/mb-NNNN/` for probes. Packs store pointers, not pasted dumps.
- **How packs link to them:** Merge-Readiness Pack verification bundle and manifest. Consultation Request Pack evidence bundle for probes that justified an escalation.

## Changelog

| Version | Date | Change | Source | Approved by |
|---|---|---|---|---|
| 1 | 2026-10-27 | Initial runbook from CI, package scripts, and branch protection. T-1 covers schema changes. | Scenario 1 bootstrap | Sam |
| 2 | 2026-11-02 | Exploration policy: T-1 CRPs for schema-affecting ranking changes must attach the discriminating latency probe. | RR-MB-0001-02 | Sam |
