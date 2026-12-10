# ASE examples

Worked scenarios for using the Agentic Software Engineering packs in an agentic IDE (Cursor). Each scenario is a walkthrough: who acts, which skill is invoked, what artifact is created or updated, and what the conversation looks like.

## Assumptions

- Skills from this repo are installed under `.cursor/skills/` (or the user skills store).
- Artifacts live under `ase/` as described in the root [README](../README.md).
- Humans approve Mission Briefs, Mentorship Packs, Workflow Runbooks, and Resolution Records. Agents draft, escalate, execute, and assemble evidence.
- Humans name the artifact and the outcome in chat ("Approve MB-0001", "Decision on CRP-MB-0001-01: option A"). Agents do not infer an approval or a decision. If the artifact, the outcome, or whether the message is an approval is ambiguous, the agent stops and asks.
- "Agent" means a Cursor Agent / Composer session working against the repo.

## Skills used

| Skill | Artifact |
|---|---|
| [ase-mentorship-pack](../skills/ase-mentorship-pack/SKILL.md) | Mentorship Pack (`MP-*`) |
| [ase-workflow-runbook](../skills/ase-workflow-runbook/SKILL.md) | Workflow Runbook (`WR-*`) |
| [ase-mission-brief](../skills/ase-mission-brief/SKILL.md) | Mission Brief (`MB-*`) |
| [ase-continuity-pack](../skills/ase-continuity-pack/SKILL.md) | Continuity Pack (`CP-MB-*`) |
| [ase-consultation-request](../skills/ase-consultation-request/SKILL.md) | Consultation Request Pack (`CRP-*`) |
| [ase-merge-readiness](../skills/ase-merge-readiness/SKILL.md) | Merge-Readiness Pack (`MRP-*`) |
| [ase-resolution-record](../skills/ase-resolution-record/SKILL.md) | Resolution Record (`RR-*`) |

## Scenarios

| # | File | Story | Packs exercised |
|---|---|---|---|
| 1 | [01-bootstrap-substrate.md](01-bootstrap-substrate.md) | First week: encode team norms and the delivery SOP before any agent feature work. | Mentorship Pack, Workflow Runbook |
| 2 | [02-feature-relevance-sort.md](02-feature-relevance-sort.md) | Ship "sort catalog by relevance": brief → parallel experiments → escalation → resolve → deliver → review → roll lesson back. | All seven packs |
| 3 | [03-handoff-resume-and-hotfix.md](03-handoff-resume-and-hotfix.md) | End-of-day handoff, agent swap next morning, then a production hotfix that updates governance. | Continuity Pack, Mission Brief, CRP, RR, Mentorship / Runbook updates |

Read them in order the first time. Scenario 2 is the full loop; 1 and 3 zoom into the start and the learning edges.

The completed packs for scenario 2 are browsable under [ase/](ase/README.md).
