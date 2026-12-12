# Scenario 3 — Handoff, resume, and a hotfix lesson

**Team:** Same catalog squad. Sam ends the day mid-mission; Riley picks up next morning with a fresh Cursor Agent. Later, a production incident forces a small hotfix mission that must update governance, not just patch code.
**Prerequisite:** [Scenario 2](02-feature-relevance-sort.md) style substrate; this can sit mid-MB-0001 or as a separate `MB-0002`.

Two tightly scoped walks:

1. **Continuity across people and agents** — the Learning Paradox in miniature.
2. **Hotfix with escalation and roll-back** — speed without skipping the control loop.

---

## Part A — End of day handoff

### Context

Sam's Agent has finished Stream 1 (migration + dual-read) for relevance sort. Stream 2 is half-done. Sam is OOO tomorrow; Riley covers.

**Where:** Cursor Agent chat on Sam's machine, end of day.
**Who:** Sam → Agent → (async) Riley.
**Skill:** `ase-continuity-pack`
**Updates:** `ase/missions/MB-0001/continuity/CP-MB-0001.md`

### Interaction

Sam:

> Update the Continuity Pack for MB-0001. Reset reason: end of day / handoff. Owner: Riley. Be ruthless about next steps and dead ends. I should be able to disappear.

Agent rewrites (not appends):

| Section | Content (abridged) |
|---|---|
| Current snapshot | Branch `mb-0001/relevance-impl`; Stream 1 merged; Stream 2 adds `sort=relevance` parsing — tests red on tie-breaking; dual-read flag default off |
| Decisions | RR-MB-0001-01 schema path; within-envelope: B-tree on `(relevance_score, id)` for stable ties |
| Next steps | 1) Fix tie-break test fixture 2) Finish contract tests for default sort unchanged 3) Only then start Stream 3 backfill job |
| Execution authority | Sam in chat, 2026-10-29, “Execute RR-MB-0001-01.” Covers all three streams. Stream 1 verified. |
| Dead ends | On-read compute without cache (bench fail); sorting in app memory (rejected — cardinality) |
| Evidence pointers | `tmp/bench-bets/`, CI run URL, failing test name |
| Handoff | `owner: Riley`, `pending_consults: []`, `pending_execution: [RR-MB-0001-01]`, `mission_version: 2` |

Sam skims for one minute (the pack's design goal), commits Continuity Pack + WIP branch, pings Riley with the path only — not a essay.

### Next morning — resume with a new agent

**Where:** Riley's Cursor Agent (new session / agent swap).
**Who:** Riley → Agent.
**Skills:** `ase-continuity-pack` (resume), then normal execution against Mission Brief.

Riley:

> Resume MB-0001 from its Continuity Pack. Verify snapshot against git status and the failing test. Do not re-explore dead ends.

Agent:

1. Reads `MB-0001@2`, Continuity Pack, linked RRs.
2. Runs `git status`, checks out branch, runs the named failing test.
3. Notes any drift under Current snapshot (e.g. Sam pushed one more commit).
4. Verifies the active brief, open CP, governing versions, current RR and Sam's recorded authority covering Stream 2. Runs the required baseline checks against the agreed base revision. If a gate fails, stops and reports it.
5. With gates passed, fixes the work-in-progress fixture and continues Stream 2. The RR stays queued until all streams are verified. Without recorded authority, Riley's general resume would leave that RR on hold.

No new Mission Brief. No re-discovery of why schema was chosen — RR-MB-0001-01 and Continuity carry that.

**Paradox interrupt:** Learning (session amnesia) → Continuity Pack + Resolution Records as engineered memory.

---

## Part B — Production hotfix under pressure

### Context

A week after relevance ships, on-call sees elevated p95 when `sort=relevance` combines with a vendor filter. Priya wants it "fixed today." Temptation: open Cursor and patch. ASE move: tiny mission, tight envelope, still leave a decision trail.

**Where:** Incident channel + Cursor.
**Who:** Riley (on-call) + Alex (approver for high-risk prod).
**Creates:** new mission `MB-0002` (hotfix), possible CRP, RR, Mentorship update.

### Step B1 — Micro Mission Brief

**Skill:** `ase-mission-brief`

Riley:

> Use ase-mission-brief for an urgent hotfix: p95 regression on GET /catalog/items when sort=relevance and vendor_id filter are combined. Non-goal: redesign scoring. Envelope: index or query-plan fix only; no API shape change. Risk high. Load MP-catalog-general@2 and WR-catalog-default@2.

Agent drafts thin brief:

- Objective: restore p95 within budget for the combined query.
- ACs: staging repro green; explain plan uses expected index; no default-sort change; feature flag to disable relevance sort if needed.
- Must-escalate: dropping columns, changing score formula, forced deploy without canary → Alex.
- Budgets: fix same day; canary 10% for 30 minutes.

Alex in chat:

> Approve MB-0002 and set it active. Owner Riley, approver Alex, risk_tier high.

Agent sets `status: active` only after that sentence. A bare "ship it" would be challenged.

### Step B2 — Repro and bounded experiment

Riley:

> Reproduce on staging snapshot. At most two disposable query plans. Discriminating check: explain + p95 script we used in MB-0001. Update Continuity as you go.

Agent reproduces, tries composite index `(vendor_id, relevance_score, id)` vs rewriting `ORDER BY`. Check selects composite index. Within envelope — proceed. Continuity Pack `CP-MB-0002` records the rejected rewrite (dead end: planner ignored rewrite under realistic stats).

### Step B3 — Optional consult (when temptation exceeds envelope)

If the "easy" fix is changing score weights:

The agent opens `CRP-MB-0002-01`, adds it to `pending_consults` and routes it to Alex. Alex chooses the index path and requires the weights to stay fixed. After Alex signs off on the high-risk draft, the agent activates `RR-MB-0002-01`, resolves the CRP and queues the remaining index work. It waits for Riley's “Execute RR-MB-0002-01”, records that instruction and clears the queue only after verification.

If the index fix stays in envelope, skip CRP; note decision in Continuity as `within envelope`.

### Step B4 — Ship with evidence, not vibes

**Skill:** `ase-merge-readiness`

Riley:

> Assemble MRP for MB-0002. Include explain plans before/after and canary plan.

Agent produces `MRP-MB-0002` with scope-to-proof, verification commands actually run, rollout/canary, and link to incident ticket. PR is small; Alex reviews Summary + explain diff, not the whole repo history.

Alex:

> Accept MRP-MB-0002. Record the merge judgment. Mentorship roll-back: add an invariant that combined filter+relevance queries need an explicit query-plan acceptance property on ranking missions.

### Step B5 — Resolution and governance roll-back

**Skills:** `ase-resolution-record`, then approved `ase-mentorship-pack` / `ase-workflow-runbook` edits

Assuming the optional consult occurred, the agent drafts `RR-MB-0002-02-merge-mb-0002.md` (otherwise sequence `01`). It records the proposed governance edits separately.

| Roll-back target | Proposal |
|---|---|
| Mentorship Pack | `[invariant]` Ranking list endpoints that accept filters MUST include a query-plan or EXPLAIN acceptance property for the top N filter combinations from production telemetry. `Enforced via:` propose WR check / brief completeness. |
| Workflow Runbook | Add brief completeness reminder or `C-n` doc check: ranking missions list filter combinations under validation plan. |
| Mission Brief (template / future) | Example AC snippet for EXPLAIN budgets. |

Alex signs off on the high-risk review RR. The agent verifies the reviewed commit, checks the runbook gates and confirms both queues are empty. It records the accepted outcome and RR link, closes MB-0002 and both mission packs and pushes the closure. The human merges later. Alex and Sam approve the separate governance proposals for the source pack and runbook respectively. The closed mission pack stays frozen.

---

## Interaction checklist (copy for your own incidents)

| Step | Who | Skill | Artifact | Done when |
|---|---|---|---|---|
| Handoff | Outgoing human → Agent | `ase-continuity-pack` | CP updated, `owner` = next human | Readable in &lt;1 minute |
| Resume | Incoming human → Agent | `ase-continuity-pack` | Snapshot verified vs reality | Next steps started; dead ends skipped |
| Hotfix brief | Human → Agent → Approver | `ase-mission-brief` | MB approved and explicitly activated | Entry gates passed |
| Boundary hit | Agent | `ase-consultation-request` | CRP open + Continuity pending | Decision-maker has one question |
| Decision | Human → Agent | `ase-resolution-record` | RR active, CP tracks remaining work | Explicit execution authority checked before acting |
| Deliver | Agent → Reviewer | `ase-merge-readiness` | MRP + PR Summary | Judgment and RR recorded, mission closed on gated acceptance |
| Learn | Reviewer → Agent → Approver | RR roll-back + MP/WR | Version bumps | Class of failure addressed |

---

## How Parts A and B fit the mailbox model

**Human mailbox during handoff**

- Continuity Pack at handoff (Riley confirms owner/next steps).
- Later: MRP-MB-0002, any CRP, RR approvals, Mentorship update proposal.

**Agent mailbox during resume / hotfix**

- Active Mission Brief, Mentorship Pack, Workflow Runbook, Continuity Pack, Resolution Records that constrain the path.

```mermaid
flowchart LR
  subgraph day1 [Day 1 Sam]
    E[Execute streams]
    CP1[Continuity Pack handoff]
    E --> CP1
  end
  subgraph day2 [Day 2 Riley]
    R[Resume from CP]
    E2[Finish mission]
    CP1 --> R --> E2
  end
  subgraph incident [Later incident]
    MB2[MB-0002 hotfix brief]
    MRP2[MRP-MB-0002]
    RR[Active review RR and gated closure]
    MB2 --> MRP2 --> RR
  end
```

## Takeaway

Cursor sessions are ephemeral; packs are not. Handoffs fail when state lives in chat. Hotfixes fail the organization when they only live as commits. Continuity Packs bridge sessions; Resolution Records + Mentorship/Runbook roll-back bridge incidents into the next mission's starting IQ.
