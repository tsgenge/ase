# Agentic SE Packs

Templates and agent skills for the structured artifacts defined in Ahmed E. Hassan's *Agentic Software Engineering: Building Trustworthy Software with Stochastic Teammates at Unprecedented Scale* ([free PDF and site](https://agenticse-book.github.io/)).

Schemas follow the book's Appendix A reference tables. This repo covers **what** goes in each artifact and **how** to use it. For **why**, read the book.

## SpecKit vs ASE

[SpecKit](https://github.com/ase-spec/speckit) is a framework for building and maintaining software specifications. It provides a structured approach to defining, managing, and evolving software specifications. However, it absolutely sucks at handling unknown unknowns; the process of feedback, dealing with those spanners and 11th hour cock ups that define engineering in complex systems. It smells of waterfall, grounded in a fiction of how non-engineers *think software* should be built, and engineers intuit this (correctly in the authors view).
ASE provides a feedback orientated, bounded mechanism that builds reliable trust at scale. More importantly (probably), its actually engaging for the engineer to take part in the process. Agents are given autonomy and freedom (unless speckit tasks) while providing clear constraints and validations, that are checked throughout. Engineers are involved when it matters and are key players in critical mission breaking decisions. They aren't sidelined.

Read [Spec Kit PDLC](./docs/Spec%20Kit%20PDLC.md) for a quick comparison between ASE and Spec Kit.
Read [Paradoxes](./docs/Paradoxes.md) for a deeper dive into the paradoxes of agent driven software engineering.
Read [Clusters](./docs/Clusters.md) for an overview of the powers of agents and how we can use them.

## Artifacts

| Artifact | ID | Authored by | Approved by | Produced when | Skill |
|---|---|---|---|---|---|
| Mission Brief | `MB-NNNN` | Human (agent may draft) | Human | Starting a task | [ase-mission-brief](skills/ase-mission-brief/SKILL.md) |
| Mentorship Pack (source) | `MP-<slug>` | Human (agent proposes updates) | Human | Once per repo (cross-cutting), plus per domain, folder, or change class as needed; updated after corrections | [ase-mentorship-pack](skills/ase-mentorship-pack/SKILL.md) |
| Mentorship Pack (mission) | `MP-MB-NNNN` | Agent, derived from source packs | Human, with the Mission Brief | Drafting a Mission Brief; refreshed when a source pack or the touch set changes | [ase-mentorship-pack](skills/ase-mentorship-pack/SKILL.md) |
| Workflow Runbook | `WR-<slug>` | Human (agent may propose) | Human | Once per repo / workflow | [ase-workflow-runbook](skills/ase-workflow-runbook/SKILL.md) |
| Continuity Pack | `CP-MB-NNNN` | Agent, human-defined structure | Mission owner reviews | Reset points: handoff, compaction, agent swap, end of day | [ase-continuity-pack](skills/ase-continuity-pack/SKILL.md) |
| Consultation Request Pack | `CRP-MB-NNNN-NN` | Agent | Target role decides | Decision boundary or consult trigger hit | [ase-consultation-request](skills/ase-consultation-request/SKILL.md) |
| Resolution Record | `RR-MB-NNNN-NN` | Agent drafts; risk-tiered human approval | Human | Explicit consult decision or review judgment | [ase-resolution-record](skills/ase-resolution-record/SKILL.md) |
| Merge-Readiness Pack | `MRP-MB-NNNN` | Agent | Human merge judgment | Delivery | [ase-merge-readiness](skills/ase-merge-readiness/SKILL.md) |

Each skill folder holds `SKILL.md` (usage) and one or more schema templates under `references/`. Humans can fill templates by hand. Agents use the skills.

## Lifecycle

```mermaid
flowchart LR
  MP[Source Mentorship Packs] -->|select + excerpt| MMP[Mission Mentorship Pack]
  MMP --> MB
  WR[Workflow Runbook] --> MB
  H((Human intent)) --> MB[Mission Brief]
  MB -->|approved then ordered active| G{Entry gates}
  G -->|pass| X[Agent execution]
  X -->|reset points| CP[Continuity Pack]
  X -->|decision boundary| CRP[Consultation Request Pack]
  CRP -->|named decision| RR[Resolution Record]
  RR -->|active with unfinished work| CP
  CP -->|resume authorized work| G
  X -->|delivery| MRP[Merge-Readiness Pack]
  MRP -->|named judgment| RR
  RR -->|active review RR| R{Outcome}
  R -->|changes required| F[Classify feedback]
  F -->|decision needed| CRP
  F -->|authorized correction| G
  R -->|reject| HLD[Pause for owner decision]
  HLD -->|resume for rework| F
  HLD -->|reconcile and replace| SUP[Mission superseded]
  R -->|accept and delivery gates pass| CLS([Mission closed<br/>MB done · CP closed · MP-MB closed])
  RR -.->|roll-back| MP
  RR -.->|roll-back| WR
  RR -.->|roll-back| MB
```

1. **Once per repo/team:** author a cross-cutting Mentorship Pack and one Workflow Runbook. Add domain, folder, or change-class Mentorship Packs as areas need their own rules.
2. **Per task:** write a Mission Brief. While drafting it, form the mission's focused Mentorship Pack from the source packs its touch set needs. If mission specific workflow runbooks are needed, create them from the core runbook. Get all approved together. `approved` means cleared but held; execution begins only when the human orders it, which flips the brief to `active`.
3. **During execution** record allowed decisions in Continuity. Stop affected work at a decision boundary. Keep consultations pending through clarification and risk-tier approval. An active Resolution Record closes the decision.
4. **On handoff** keep unfinished RR work in `pending_execution` until verified. Require explicit execution authority for that decision, either alongside the original choice or later (“Execute RR-MB-0001-01”). “Resume MB-0001” alone leaves unauthorized items on hold.
5. **At delivery** assemble the Merge-Readiness Pack and optional PR. Record each review judgment through an RR. For `changes required`, log in-envelope corrections against existing ACs and refresh evidence. Escalate changed requirements, constraints, approach or triggers, including retrospective decisions. On `reject`, pause for owner-directed rework or supersession.
6. **At final acceptance** require an active review RR for the reviewed revision, passing delivery gates and empty queues. Set the brief to `done`, close the Continuity and mission Mentorship Packs and record the PR URL or branch and reviewed commit. Merge separately under repo policy.
7. **Roll-back** proposals in the RR require separate approval. Apply reusable edits to the source Mentorship Pack, repo runbook or brief template. Refresh affected active missions and preserve closed packs.

**Proportional challenge.** Low-risk MBs/MRPs may skip challenge. Medium risk requires a recorded challenge and recommends another model; high risk requires a different model or a human other than the change author. Classify from the highest matching runbook/MP definition—never default to low—and recheck the delivered diff. `selfApproval` controls only whether one human can hold approval roles; it never relaxes challenge.

## Example Lifecycle
| Step | Owner | Action | Conditional |
|---|---|---|--|
| 1 | Human | Author cross-cutting Mentorship Pack and Workflow Runbook | |
| 2 | Human | Author domain, folder, or change-class Mentorship Packs | |
| 3 | Human & Agent | Write Mission Brief | |
| 4 | Agent | Form mission Mentorship Pack from source packs | |
| 5 | Human & Agent | Approve brief and selection, order execution, pass entry gates and execute | |
| 6 | Agent | *reset hit -->* | Update Continuity Pack at reset points |
| 7 | Agent | *boundary hit -->* | Raise Consultation Request Pack |
| 8 | Human | | Decide on the named Consultation Request Pack and review the resulting RR as required |
| 9 | Agent |  | Activate RR after tier approval, queue remaining work, execute only with authority and verify |
| 10 | Agent | Assemble Merge-Readiness Pack | |
| 11 | Human | Judge Merge-Readiness Pack | |
| 12 | Agent | Record the named judgment and obtain RR approval | Changes required → classify feedback and re-review. Reject → pause for owner |
| 13 | Agent | Verify delivery gates and close mission artifacts on final acceptance | |
| 14 | Repo merge owner | Merge per policy | When PR exists and is ready |

## Mentorship at scale

Loading every rule for a large system into each mission is expensive and dilutes attention. Mentorship is split in two:

- **Source packs** (`docs/constitution/`) are canonical and human-approved. One `cross-cutting` pack holds system-wide rules and governance. `domain`, `folder`, and `change-class` packs hold rules that only matter when that area or kind of change is in play. Each pack's frontmatter (`scope`, `applies_to`, `summary`) is enough to decide relevance without reading its body. Mission specific packs are created as needed.
- **Mission packs** (`ase/missions/MB-NNNN/mentorship/MP-MB-NNNN.md`) are what the agent loads during execution. They copy only the rules and sections that bind the mission, verbatim, each with a reference back to its source (`MP-<slug>@<v>#R-n`). They list what was excluded and what to load on demand.

Corrections flow to the source rule through its reference, are approved there, and reach mission packs by refresh.

## Mailboxes

- **Human mailbox** (needs human judgment): Mission Briefs to approve, Continuity Packs at handoff, Consultation Request Packs to decide, Merge-Readiness Packs to judge, Resolution Records to approve, Adhoc decision post execution, proposed Mentorship Pack updates.
- **Agent mailbox** (governs execution): Mission Briefs, Workflow Runbooks, mission Mentorship Packs, Resolution Records, Continuity Packs, required pack outputs.

## Starting prompts

| You want to | Say |
|---|---|
| Set up team norms | "Use ase-mentorship-pack to create a cross-cutting Mentorship Pack for this repo from AGENTS.md, rules, and CI config." |
| Codify an area | "Use ase-mentorship-pack to create a folder Mentorship Pack for `src/billing/**`." |
| Refresh mission mentorship | "Refresh the mission Mentorship Pack for MB-0003." |
| Define the delivery process | "Use ase-workflow-runbook to draft a runbook for this repo." |
| Start a task | "Use ase-mission-brief to draft a Mission Brief for: <goal>." |
| Hand off / pause | "Update the Continuity Pack for MB-0003." |
| Execute a decision | "Execute RR-MB-0003-01." |
| Answer a consult | "Decision on CRP-MB-0003-01: option B. Record it." |
| Review delivered work | "Assemble the Merge-Readiness Pack for MB-0003." |
| Turn a correction into a norm | "Propose a Mentorship Pack update from my review comments." |

Name the artifact and the outcome. The agent must ask when either is ambiguous, and must not treat "looks good" as an approval or a decision.

## Installing the skills

Copy (or symlink) the folders under `skills/` into one of:

| Tool | Project scope | Personal scope |
|---|---|---|
| Cursor | `<repo>/.cursor/skills/` | Your user skills store |
| Claude Code | `<repo>/.claude/skills/` | `~/.claude/skills/` |

```powershell
Copy-Item -Recurse c:/source/ase/skills/* <repo>/.cursor/skills/
```

The skills are auto-invocable. To load them only on explicit request, add `disable-model-invocation: true` to the frontmatter.

## Repo options

Each skill can carry per-repo options in `references/options.json` inside its own folder, so options travel with the repo's skill install and stay out of personal skill stores. The standalone skills (`ase-mission-brief`, `ase-mentorship-pack`, `ase-workflow-runbook`) check their own file on first invoke — `ase-mission-brief` checks every declaring skill's file — and invoke `ase-set-options` when anything is unset. `ase-set-options` prompts the human one question at a time (return accepts the default for paths, booleans require a choice) and writes each answer into every declaring skill's `references/options.json` (creating the skill folder with only `references/` if the skill is not installed yet). Mission-scoped skills (`ase-continuity-pack`, `ase-consultation-request`, `ase-merge-readiness`, `ase-resolution-record`) never run without a Mission Brief, so they read their options passively and never prompt.

| Option | Declared by | Effect |
|---|---|---|
| `commitAfterAseAction` | all artifact skills | Commit after each stage / ASE action (default: off) |
| `selfApproval` | `ase-mission-brief`, `ase-merge-readiness`, `ase-resolution-record` | Let the same human hold approval roles (default: `true`, solo-friendly); never permits agent approval or changes challenge rules |
| `mentorshipPackPath` | `ase-mission-brief`, `ase-mentorship-pack` | Repo-relative path to source Mentorship Packs (default `docs/constitution`) |
| `workflowRunbookPath` | `ase-mission-brief`, `ase-workflow-runbook` | Repo-relative path to repo Workflow Runbooks (default `docs/runbooks`) |
| `missionsPath` | all artifact skills | Repo-relative root for `MB-NNNN/` mission folders (default `ase/missions`) |
| `createPrAtMergeReadiness` | `ase-merge-readiness` | Open the PR automatically at merge readiness |
| `mergePrOnAccept` | `ase-merge-readiness` | Merge a verified PR after final acceptance and closure (default: human merges) |

`ase-resolution-record` resolves the two pack/runbook paths from the `ase-mentorship-pack` and `ase-workflow-runbook` files.

Skills are validated in CI (`.github/workflows/validate-skills.yml`): [skill-validator](https://github.com/agent-ecosystem/skill-validator) checks spec conformance, internal links, and content quality, and `build/validate_options.py` checks every `references/options.json` against its skill's schema.

## Conventions in a target repo
NB: These are also set on first run of the skill.

```
ase/
  missions/
    MB-NNNN/
      MB-NNNN-<slug>.md
      mentorship/                      MP-MB-NNNN.md (derived from ase/mentorship/)
      continuity/                      CP-MB-NNNN.md
      consults/                        CRP-MB-NNNN-NN-<slug>.md
      resolutions/                     RR-MB-NNNN-NN-<slug>.md
      merge-readiness/                 MRP-MB-NNNN-<slug>.md
docs/
  constitution/
  runbooks/
```

Source Mentorship Packs and Workflow Runbooks stay at the top level: they are repo-wide, not bounded by one mission. Everything else, including the mission's focused Mentorship Pack, lives under the mission it belongs to.

- **IDs:** `MB-NNNN` is unique **repo-wide**: before allocating, search `ase/missions/` for the highest existing `MB-` number and add one. Mission-scoped packs embed the mission number in the ID — `CRP-MB-NNNN-NN`, `RR-MB-NNNN-NN`, `MRP-MB-NNNN` — so they are unique by construction and are allocated by searching only that mission's folder (`NN` is a per-mission sequence starting at `01`; `MRP` is one per mission and takes no sequence). A Continuity Pack, mission Mentorship Pack, and mission runbook use their mission's number (`CP-MB-NNNN`, `MP-MB-NNNN`, `WR-MB-NNNN`). Named artifacts (`MP-<slug>`, `WR-<slug>`) are repo-level and use a stable slug. Two branches started together can still pick the same `MB` number or the same sequence inside one mission; resolve on merge by renumbering the later pack and updating every link to it.
- **Frontmatter:** YAML. It carries ID, version, status, owner, and links, and is what makes packs routable.
- **References:** use `ID@version` for governing artifacts (`MP-backend@3`) and relative paths for files. Cite a Mentorship rule as `MP-backend@3#R-7` and a section as `MP-backend@3§2`. Rule IDs are stable across versions.
- **Versions:** integer for versioned artifacts. Brief decisions and editorial corrections bump the version. Status events use the current version, and inline continuity has its own metadata.
- **Version control:** all artifacts are committed and reviewed like code.
- **Section tags:** sections are tagged `[core]` (start here) or `[extend]` (harden later). The book recommends starting with a minimum viable subset. Which sections count as core is this repo's choice, not the book's.

See [GLOSSARY.md](GLOSSARY.md) for terms.
