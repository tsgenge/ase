# Scenario 1 — Bootstrap the ASE substrate

**Team:** Catalog platform squad (Alex = tech lead, Sam = senior engineer, Jordan = staff/platform).
**Repo:** `catalog-api` (Node + Postgres, already has CI, `AGENTS.md`, `.cursor/rules/`).
**Goal:** Before agents ship features, encode "how we build here" and "how agent work must run" as durable packs.

Without this step, every Cursor session reinvent norms from chat folklore. Mentorship Pack + Workflow Runbook are the human-authored control plane.

---

## Cast and tools

| Actor | Role in this scenario |
|---|---|
| Alex | Owns norms; approves Mentorship Pack |
| Sam | Owns delivery SOP; approves Workflow Runbook |
| Cursor Agent (session A) | Drafts packs from existing sources |

Skills: `ase-mentorship-pack`, `ase-workflow-runbook`.

---

## Step 1 — Ask the agent to mine norms

**Where:** Cursor Agent chat, repo root.
**Who:** Alex → Agent.
**Skill:** `ase-mentorship-pack`
**Creates:** draft `ase/mentorship/MP-catalog-general.md` (`status: draft`)

### Interaction

Alex:

> Use ase-mentorship-pack to create a Mentorship Pack for this repo from AGENTS.md, .cursor/rules/, CONTRIBUTING.md, and CI config. Prefer invariants over preferences. Flag anything you invent.

Agent:

1. Reads `AGENTS.md`, `.cursor/rules/*.mdc`, `CONTRIBUTING.md`, `.github/workflows/ci.yml`.
2. Drafts six sections (map, engineering intent, operating playbook, context engineering rules, governance and safety, lifecycle).
3. Tags each rule `[invariant]` or `[preference]`.
4. For every essential `[invariant]`, fills `Enforced via` with `none: propose WR gate` where CI does not already cover it.
5. Returns a short summary: what was mined, what was ambiguous, what needs Alex's call.

### Human refinement

Alex in chat:

> Drop the "always rewrite comments" preference — we don't care. Make "no secrets in logs" an invariant. Schema changes must escalate to me.

Agent revises the draft in place. Alex skims the file in the editor, then:

> Approve MP-catalog-general. Set status active, version 1.

**Artifact state:** `MP-catalog-general@1`, `status: active`.

---

## Step 2 — Turn CI into a runbook

**Where:** Same or new Cursor Agent chat.
**Who:** Sam → Agent.
**Skill:** `ase-workflow-runbook`
**Creates:** draft `ase/runbooks/WR-catalog-default.md`

### Interaction

Sam:

> Use ase-workflow-runbook to draft a runbook for this repo. Inventory CI, package scripts, and branch protection. Pull in every Mentorship Pack invariant marked "none: propose WR gate".

Agent:

1. Inventories `npm test`, `npm run lint`, migration check job, required PR reviewers.
2. Drafts `[core]` sections: entry gate, stages `S-1..S-n`, checks `C-n`, escalation triggers `T-n`.
3. Maps Mentorship invariants into gates — e.g. schema change → `T-1` (escalate to tech lead, risk medium/high).
4. Defines baseline readiness from `incomplete` through `right-time-to-land`, with reviewer acceptance required for `merge-ready`.
5. Lists required outputs per stage (Continuity Pack at reset points, CRP on `T-n`, MRP at delivery).

### Human refinement

Sam + Alex briefly in PR or chat:

- Cap parallel agent streams at 3 (attention cost).
- Exploration policy: at most 3 disposable bets; define discriminating check before generating options.
- Required reviewers stay human for `risk_tier: high`.
- Risk tiers use observable change classes; the highest match wins and uncertainty asks the human rather than defaulting to low.

Sam:

> Approve WR-catalog-default and set status active. Wire C-1 lint and C-2 unit tests into CI as today; leave consult triggers as agent-enforced until we add a hook.

**Artifact state:** `WR-catalog-default@1`, `status: active`.

---

## Step 3 — Make the packs discoverable

**Where:** Editor + short PR.
**Who:** Alex / Sam (humans).
**Creates / updates:** `AGENTS.md` pointer; optional `.cursor/rules` one-liner.

### Interaction

Humans (not the agent as source of truth):

```markdown
# AGENTS.md
Follow ase/mentorship/MP-catalog-general.md and ase/runbooks/WR-catalog-default.md.
Do not duplicate their rules here.
```

PR description: "Bootstrap ASE substrate — MP + WR only, no product change."
Reviewer Jordan spot-checks that invariants match CI reality.

---

## What exists after this scenario

```
ase/
  mentorship/MP-catalog-general.md      # MP-catalog-general@1
  runbooks/WR-catalog-default.md        # WR-catalog-default@1
```

Mailbox state:

- **Human:** nothing pending (packs approved).
- **Agent:** future Mission Briefs must reference `MP-catalog-general@1` and `WR-catalog-default@1`.

## Paradoxes this substrate already targets

| Pack | Interrupts |
|---|---|
| Mentorship Pack | Context (priority of rules), Learning (norms persist across sessions) |
| Workflow Runbook | Eagerness (entry/gates), Tunnel vision (readiness levels), Eagerness at boundaries (`T-n` → CRP) |

Next: [Scenario 2](02-feature-relevance-sort.md) runs a real feature against this substrate.
