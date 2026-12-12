# Glossary

Terms as used in these templates, after the book's Appendix B.

| Term | Meaning |
|---|---|
| AI teammate | A stochastic contributor that executes work, proposes changes, and produces evidence inside constraints. |
| Mission Brief | The unit of delegation: intent, conceptual plan, context pointers, acceptance properties, autonomy envelope, evidence obligation. |
| Conceptual plan | Strategy, checkpoints, and slow-mode triggers. Not a step-by-step script. |
| Slow-mode trigger | A condition under which the agent must slow down: explore alternatives, consult, or stop. |
| Autonomy envelope | Allowed decisions, must-escalate decisions (with target role), and forbidden actions. |
| Evidence obligation | What proof must exist at the end of the work. |
| Continuity Pack | Bounded, resumable mission state, updated at reset points. It can be folded into the Mission Brief as a "Current State" section. |
| Reset point | Handoff, context compaction, agent swap, or end of day. |
| Mentorship Pack | Reusable rulebook for "what good looks like here": map, intent, playbook, context rules, governance. Source packs are scoped cross-cutting, domain, folder, or change-class. |
| Mission Mentorship Pack | A focused pack for one mission, derived from source packs: verbatim excerpts with references back, an exclusion list, and load-on-demand pointers. Never edited to change a rule. |
| Touch set | The files, modules, domains, and change classes a mission may affect, declared in Mission Brief §4. Used to select source Mentorship Packs. |
| Invariant / preference | Priority semantics for rules. An invariant must hold. A preference guides a trade-off. |
| Workflow Runbook | The execution SOP: stages, gates, deterministic checks, triggers, required outputs. |
| Gate | A checkpoint that must pass before proceeding. It can be deterministic, human, or agentic. |
| Consultation Request Pack | A structured, routable escalation: decision statement, options, evidence, blast radius, crisp question. |
| Merge-Readiness Pack | The evidence bundle proving delivered work meets its Mission Brief. |
| Scope-to-proof map | Each acceptance property mapped to a check and to the evidence for it. |
| Plan ledger | Conceptual plan vs executed plan, with a divergence map and rationale links. |
| Exploration archive | Summarised experiments and rejected approaches, with pointers to full detail. |
| Machine-readable manifest | Structured index of evidence building blocks: ids, pointers, optional checksums, access class. |
| Layered readiness | Incomplete (`incomplete`) → code complete (`code-complete`) → merge-ready (`merge-ready`) → integration-ready (`integration-ready`) → right time to land (`right-time-to-land`). |
| Execution authority | An explicit human instruction to implement a decision, recorded with its scope in Continuity. |
| Final acceptance | An active acceptance record for the reviewed revision with passing delivery gates and empty queues. It closes the mission independently of PR merge. |
| Resolution Record | A durable decision record linked to its triggering pack(s) and rolled back into governance artifacts. |
| Roll-back | Applying a resolution's lesson to a Mentorship Pack, Workflow Runbook, or Mission Brief template. |
| Human / agent mailbox | Structured queues of artifacts awaiting human judgment, or governing agent execution. |
