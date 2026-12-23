# Scenario 2 — Feature: sort catalog by relevance

**Team:** Same catalog squad. Alex = tech lead, Sam = implementer (pairs with Cursor), Priya = product.
**Prerequisite:** [Scenario 1](01-bootstrap-substrate.md) packs are active.
**Story:** Priya wants the catalog list endpoint to support `?sort=relevance` for the storefront search results page. Relevance is underspecified; shipping the wrong shape is expensive.

This scenario walks the full pack loop inside Cursor: brief → experiments → escalate → resolve → continue → merge evidence → review → roll a lesson into governance.

---

## Cast and tools

| Actor | Role |
|---|---|
| Priya | Product intent; answers "what good looks like" |
| Sam | Mission owner; approves brief; drives Cursor |
| Alex | Tech lead; decides schema/escalations; merge judgment |
| Cursor Agent | Drafts packs, runs experiments, implements, escalates, assembles MRP |

Skills used in order: `ase-mission-brief` → `ase-continuity-pack` → `ase-consultation-request` → `ase-resolution-record` → (execution) → `ase-merge-readiness` → `ase-resolution-record` → `ase-mentorship-pack` (proposed update).

---

## Step 1 — Capture messy intent as a Mission Brief

**Where:** Cursor Agent chat.
**Who:** Sam (+ Priya on a short call / Slack paste).
**Skill:** `ase-mission-brief`
**Creates:** `ase/missions/MB-0001/MB-0001-catalog-relevance-sort.md` (`status: draft`)

### Interaction

Sam pastes Priya's notes and says:

> Use ase-mission-brief to draft a Mission Brief for: add `sort=relevance` to `GET /catalog/items`. Notes below are messy on purpose. Load MP-catalog-general and WR-catalog-default. Highlight inferences. Do not execute.

```
want relevance sort for search results page
maybe use existing popularity? or click-through?
don't break default created_at sort
perf matters on 2M row catalog
mobile clients already ship next week so API shape should be stable
```

Agent:

1. Allocates `MB-0001` (searches `ase/missions/` for highest `MB-`).
2. Loads `WR-catalog-default@1` and the cross-cutting `MP-catalog-general@1` for owners and risk tiers.
3. Fills `[core]` sections; marks inferences vs stated facts.
4. Forms `ase/missions/MB-0001/mentorship/MP-MB-0001.md` with `ase-mentorship-pack`: matches the touch set against each source pack's `applies_to`, excerpts the binding rules with `MP-catalog-general@1#R-n` references, and lists exclusions.
5. Asks ≤5 questions that change scope, risk, or verification — e.g. definition of relevance, backwards compatibility of default sort, latency budget, whether a new column is in play.

### Human refinement (Sloppy In, Clean Out)

Priya + Sam answer in chat:

- Relevance v1 = weighted blend of recency + purchase count (weights product-owned).
- Default sort unchanged when `sort` omitted.
- p95 latency budget: +5ms over current list endpoint on staging data.
- Schema change allowed only with Alex's approval (already a Mentorship invariant / runbook `T-1`).

Sam:

> Reissue MB-0001 with those answers. Leave status draft. I will approve or reject the reissue explicitly.

Agent revises: objective, non-goals (no personalization, no ML ranker), ACs with check methods, curated context pointers (not pasted schemas), autonomy envelope (allowed: add query param + indexes on existing columns; must-escalate: new columns / backfills → Alex; forbidden: breaking default sort, touching billing). It does not change `status`.

The agent records why the runbook makes this **medium** risk and asks Priya to challenge version 1. Her strongest counterargument is that a weak relevance proxy could harm search while scope grows into ranking infrastructure. The brief disposes of this through product-owned weights, non-goals, a latency probe before design and explicit default-sort protection; it records her as challenger with `model: n/a` and sets `challenge_status: satisfied`. A human challenge is valid here; another model is recommended but not required for medium risk.

Sam reviews the file in the editor:

> Looks good, let's go.

Agent:

> MB-0001 is still draft. I need you to name it and say whether to approve it, and whether to set it active. "Looks good" is not an approval.

Sam:

> Approve MB-0001. Set status to approved, not active. Owner Sam, approver Sam, risk_tier medium. I will set it active when implementation starts.

**Artifact state:** `MB-0001@1`, `status: approved` → agent sets `active` when Sam orders execution to begin.

---

## Step 2 — Disposable bets before committing to a design

**Where:** Same mission chat (or a focused Agent session on branch `mb-0001/relevance-bets`).
**Who:** Sam ↔ Agent.
**Skill:** Mission Brief exploration policy from `WR-catalog-default` (no new pack yet — bets are evidence that will land in Continuity + later MRP exploration archive).
**Creates:** evidence under `ase/missions/MB-0001/` (notes + benchmark outputs); updates Continuity Pack.

### Interaction (Disposable Bets, Evidence Decides)

Sam:

> Execute MB-0001. Per the runbook exploration policy, give me three independent approaches for relevance v1. One must argue against a new indexed column. Define the discriminating check first. Do not implement production code.

Agent records activation in section 8, checks the governing versions and passes the entry gate before proposing the bets.

| Bet | Approach | Discriminating check |
|---|---|---|
| A | New `relevance_score` column + backfill + index | Migration time + p95 on staging dump |
| B | Compute on read from `purchases` + `updated_at` with cache | p95 and CPU on staging dump |
| C | Materialized view refreshed async | Staleness vs p95; ops complexity |

Discriminating check (agreed first): run B and a simulated A-index probe against anonymized staging snapshot; success = p95 within +5ms and no default-sort regression in existing tests.

Agent runs the disposable probes in an isolated worktree, returns an evidence pack (commands + result paths).

### Continuity update

**Skill:** `ase-continuity-pack`
**Creates:** `ase/missions/MB-0001/continuity/CP-MB-0001.md`

Sam:

> Update the Continuity Pack for MB-0001. Reset reason: end of exploration. Record dead ends.

Agent writes snapshot: bets run, B missed latency budget under load, A looks viable but needs schema — which is outside the envelope. Next step: raise consult for schema change. Dead ends: pure on-read compute without cache (failed check); cache-only B (fails cold-cache AC budget).

---

## Step 3 — Escalate the schema decision

**Where:** Agent stops production path; notifies Sam.
**Who:** Agent → Sam → Alex.
**Skill:** `ase-consultation-request`
**Creates:** `ase/missions/MB-0001/consults/CRP-MB-0001-01-relevance-schema.md` (`status: open`)

### Interaction

Agent (auto, because envelope + `WR-catalog-default T-1`):

1. Stops schema work.
2. Fills CRP: one-sentence decision, options A (column + phased backfill) vs B' (on-read + stricter cache + accept cold-path deferral), evidence table pointing at benchmark files, blast radius, rollback, crisp question.
3. Updates Continuity Pack: `pending_consults: [CRP-MB-0001-01]`, `reset_reason: consult-pending`, owner → Alex.
4. Notifies Sam in three lines:

> CRP-MB-0001-01 for Alex (blocking). Schema change for relevance_score vs compute-on-read with cache. Question: Approve A with phased rollout and backfill, or require B' until next release window?

### Human decision path

Sam forwards the CRP path (or opens it in the PR draft) to Alex. Alex reads the pack alone — no thread archaeology.

Alex in Cursor chat (or PR comment Sam pastes back):

> Decision on CRP-MB-0001-01: option A. Phased rollout, backfill behind flag, dual-read for one release. Record it.

His comparison of stored versus on-read scoring, cold-cache evidence and partially populated rows also supplies the required challenge to MB-0001@2 before the RR is approved.

---

## Step 4 — Record the resolution and unblock

**Where:** Cursor Agent chat.
**Who:** Sam confirms; Agent drafts `RR-MB-0001-01` as `status: draft`; Alex accepts it.
**Skill:** `ase-resolution-record`
**Creates:** `ase/missions/MB-0001/resolutions/RR-MB-0001-01-relevance-schema.md`

A Resolution Record has three statuses: `draft`, `active`, and `superseded`. There is no completed state. `active` means the decision is in force. It stays `active` for the life of that decision. A later record replaces it by setting this one to `superseded`.

`CRP-MB-0001-01` is medium risk, so the agent may draft the record and Alex must review it before it becomes `active`. The consult stays open until then.

### Interaction

Sam:

> Use ase-resolution-record for CRP-MB-0001-01. Decision: option A as Alex stated. Propose Mentorship roll-back only if something new became a norm. Leave the record draft until Alex accepts it.

Agent creates `RR-MB-0001-01` with `status: draft`:

1. Captures decision in Alex's words.
2. Links CRP-MB-0001-01; rationale; constraints (`MUST` dual-read one release; `MUST` feature-flag backfill; `SHOULD` drop dual-read after metrics green).
3. Roll-back section: Mentorship `none` (schema escalation already invariant); Runbook `none`; Mission Brief change proposed, not applied yet.

Alex:

> Accept RR-MB-0001-01. Set status active.

Agent then sets `RR-MB-0001-01` to `status: active` and closes the loop:

1. Sets CRP-MB-0001-01 → `resolved`, `resolution: RR-MB-0001-01`.
2. Updates the Continuity Pack: removes `CRP-MB-0001-01` from `pending_consults`, adds the decision, sets `pending_execution: [RR-MB-0001-01]`, next action = `Await authorization for RR-MB-0001-01`.
3. Bumps the Mission Brief to `@2` with a section 8 changelog row and appends `RR-MB-0001-01` to `resolutions`. The proposed brief edit is now applied.

Then the resolution workflow **stops**: the agent reports the closed-loop state (RR ID, CRP resolved, CP updated, `pending_execution` set) and awaits instruction. It does not start implementing option A in the same turn — executing a resolution is a separate step.

Sam commits `MB-0001` at version 2, `RR-MB-0001-01`, the resolved `CRP-MB-0001-01`, and the updated Continuity Pack onto `mb-0001/relevance-impl`. Step 5 starts with explicit authorization. Uncommitted files in Sam's folder are not visible to the other worktrees.

**Artifact state:** mission unblocked on `mb-0001/relevance-impl` once `RR-MB-0001-01` is executed; agents may touch schema within RR constraints.

---

## Step 5 — Execute with bounded parallelism

**Where:** Agent on branch `mb-0001/relevance-impl`.
**Who:** Sam supervises; Agent executes.
**Skills:** Mission Brief + Continuity; runbook stages/gates. Optional parallel streams per Cluster D.

### Interaction (Parallel Decomposition)

Sam:

> Resume MB-0001.

Agent:

> I verified the snapshot and entry gates. Option A is approved and queued. Should I execute RR-MB-0001-01?

Sam:

> Execute RR-MB-0001-01. Split remaining work into streams with allowed surface area and verification. Cap at three. Merge one at a time.

The agent records Sam's instruction and scope in Continuity before starting. It keeps the RR queued across handoffs until all consequences are applied and verified.

Agent proposes:

| Stream | Surface | Acceptance | Verification |
|---|---|---|---|
| 1 | Migration + dual-read repo layer | Flag off → behavior unchanged | `C-2` tests + migration dry-run |
| 2 | Query param + ranking SQL | `sort=relevance` matches AC scoring fixture | unit + contract tests |
| 3 | Backfill job + runbook notes | Job idempotent; dry-run on sample | job unit tests + dry-run log |

Sam approves the stream plan. Each stream gets its own branch, cut from that commit on `mb-0001/relevance-impl`, and its own worktree. Git will not check the same branch out in two worktrees, so the stream agents commit only to their own branches. Sam merges those branches back one at a time, with verification after each merge. One owner updates the Continuity Pack on `mb-0001/relevance-impl` after each merge, and again at end of day (see also [Scenario 3](03-handoff-resume-and-hotfix.md) for a deeper handoff).

During implementation, Agent makes a **within-envelope** decision (index column order) and notes it in Continuity as `within envelope` — no CRP. After verifying all three streams, the agent records the evidence and clears `RR-MB-0001-01` from `pending_execution`.

---

## Step 6 — Assemble merge evidence

**Where:** Agent when code is ready for review.
**Who:** Agent → Sam → Alex (reviewer).
**Skill:** `ase-merge-readiness`
**Creates:** `ase/missions/MB-0001/merge-readiness/MRP-MB-0001-catalog-relevance-sort.md`  
**Also:** PR opened; MRP Summary pasted into PR body; pack path linked.

### Interaction

Sam:

> Assemble the Merge-Readiness Pack for MB-0001. Run every required check now. Include exploration archive from the bets.

Agent:

1. Loads MB@2, WR, MP, RR-MB-0001-01.
2. Runs lint/tests/migration checks; records command + result paths (never claims unrun checks).
3. Scope-to-proof map: each `AC-n` → pass/fail/partial.
4. Plan ledger: conceptual checkpoints vs executed; schema path divergence justified by RR-MB-0001-01.
5. Exploration archive: bets A/B/C summaries + pointers.
6. Record `readiness: code-complete` and `review_outcome: pending`. The runbook requires reviewer acceptance for `merge-ready`.
7. Five-line Summary for the PR.

### Human review (post-plan review over code review)

Alex spots a gap while checking the evidence.

> Can we add the tie-break contract test?

The expected order already appears in AC-3. The agent logs the request against AC-3 in Continuity, adds the test within the approved envelope, reruns the required checks and refreshes the MRP and PR evidence at `7f3c21a`. A request to change tie-break order would instead stop that path for consultation.

Alex records the Case Against Merge for `7f3c21a`: tied or unscored rows could still be wrong despite aggregate green checks. He disposes of that objection through the new tie-break fixture and flag-off evidence, records `challenge_status: satisfied` with `model: n/a`, and leaves the staging exercise as residual rollout risk. The refreshed revision history names Cursor Agent as pack author with `model: unknown`.

If Alex reports that the team already agreed to change the default sort on a call, the agent records the speaker, meeting date, words and any work already done in a retrospective CRP. It asks Alex to confirm the outcome against the new ID, keeps the path blocked through RR approval and reconciles any existing changes against the revised brief.

Alex:

> Accept MRP-MB-0001 with the dual-read constraint from RR-MB-0001-01. Record merge judgment. Propose a Mentorship update: staging latency probes required before schema-affecting relevance changes.

---

## Step 7 — Close the loop and encode the lesson

**Where:** Cursor Agent chat after merge approval.
**Who:** Agent drafts; Alex approves governance edits.
**Skill:** `ase-resolution-record` (merge judgment), then `ase-mentorship-pack` (proposed update)

### Interaction

Agent creates `RR-MB-0001-02-merge-mb-0001.md`:

- Decision: accept merge of MB-0001 / MRP-MB-0001.
- Links MRP-MB-0001, RR-MB-0001-01.
- Roll-back:
  - Mentorship: propose new `[preference]` or `[invariant]` — "Before schema-affecting ranking changes, run discriminating latency probe on staging-sized data; attach results to CRP or MRP."
  - Runbook: propose optional check `C-n` or strengthen exploration policy evidence requirement.
  - Mission Brief template: `none` (or add a reusable AC pattern later).

The record stays draft pending medium-risk review. Alex replies:

> Approve RR-MB-0001-02 for the reviewed revision 7f3c21a.

The agent activates the RR, verifies both queues are empty, checks the revision and delivery gates, and records `review_outcome: accepted`, `review_resolution: RR-MB-0001-02` and `readiness: merge-ready`. It closes the mission at acceptance, commits the closure and pushes it to the PR branch. Sam merges later. The closed mission pack retains the rules from `MP-catalog-general@1`.

Alex separately approves the exact proposed preference for `MP-catalog-general` and Sam approves the `WR-catalog-default` exploration note. The agent applies those repo updates and links both new versions in the RR.

---

## Artifact trail at the end

Filled copies of this tree, in the final statuses, are in [ase/](ase/README.md).

```
ase/
  mentorship/MP-catalog-general.md          # @2 (latency-probe preference)
  runbooks/WR-catalog-default.md            # @2 (exploration evidence note)
  missions/MB-0001/
    MB-0001-catalog-relevance-sort.md       # @2, status: done
    mentorship/MP-MB-0001.md                # @1, frozen at acceptance
    continuity/CP-MB-0001.md
    consults/CRP-MB-0001-01-relevance-schema.md   # resolved → RR-MB-0001-01
    resolutions/
      RR-MB-0001-01-relevance-schema.md
      RR-MB-0001-02-merge-mb-0001.md
    merge-readiness/MRP-MB-0001-catalog-relevance-sort.md
```

## Interaction map (who touches what)

```mermaid
sequenceDiagram
  participant Priya
  participant Sam
  participant Agent as Cursor Agent
  participant Alex

  Priya->>Sam: Messy intent
  Sam->>Agent: ase-mission-brief
  Agent->>Sam: Draft MB-0001
  Sam->>Agent: Approve, then execute MB-0001
  Sam->>Agent: Disposable bets
  Agent->>Agent: ase-continuity-pack
  Agent->>Sam: CRP-MB-0001-01 (T-1 schema)
  Sam->>Alex: Route CRP
  Alex->>Sam: Option A
  Sam->>Agent: ase-resolution-record RR-MB-0001-01
  Alex->>Agent: Approve RR-MB-0001-01
  Sam->>Agent: Execute RR-MB-0001-01
  Agent->>Agent: Implement and verify streams
  Agent->>Sam: ase-merge-readiness MRP-MB-0001
  Sam->>Alex: PR + MRP
  Alex->>Agent: Accept + mentorship lesson
  Agent->>Alex: Draft RR-MB-0001-02
  Alex->>Agent: Approve RR-MB-0001-02
  Agent->>Agent: Check gates and close mission
  Agent->>Alex: Propose MP and WR updates
```

## Paradoxes exercised

| Moment | Paradox | Pack interrupt |
|---|---|---|
| Vague "relevance" → structured ACs | Eagerness | Mission Brief |
| Three bets before coding | Eagerness / Learning | Exploration evidence → Continuity + MRP archive |
| Schema temptation | Eagerness at boundary | CRP + RR |
| Local ranking vs default sort / latency | Tunnel vision | ACs + MRP readiness |
| Next ranking change remembers the probe | Learning | Mentorship / Runbook roll-back |

Next: [Scenario 3](03-handoff-resume-and-hotfix.md) zooms into handoff mid-mission and a hotfix that updates governance under time pressure.
