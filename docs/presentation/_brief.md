# Agentic Software Engineering: trust, autonomy, and evidence
## Presentation background
A narrative brief drawn from the ASE notes, skills, and worked examples in this repository.
### Audience
This is for modern software engineers and team leaders (engineering leads).

### Vibe
It should have a fun, lively theme that engages the audience and makes them feel like they're part of a conversation rather than a lecture.

## Agentic software development — the current state

Agentic software development has arrived with unusual speed. We have moved from autocomplete, to chat, to agents that can explore a repository, edit many files, run tests, open pull requests, and explain what they did. The machinery is impressive. The lived experience is often less so.

A grey cloud sits over our heads.

Part of that cloud is fear of replacement. Part of it is something more immediate: many AI-shaped development processes make the engineer feel valueless now. The engineer is reduced to writing increasingly elaborate instructions, inspecting endless confident diffs, and cleaning up after a system that does not remember what it learned yesterday. Worse, we are pushed to implement what we're handed (the spec), with all agency removed. Judgement — the thing experience is supposed to supply — is pushed to the edges of the process.

The dominant AI product-development lifecycle (PDLC) is no fun at all. It often looks like waterfall with better typography: write the specification, decompose it into tasks, generate the implementation, then check whether the implementation matches the specification. That model assumes the important unknowns can be removed by thinking harder before execution. In complex software systems, many unknowns only appear when the work touches reality. A query plan surprises us. An integration boundary disagrees with the local design. A performance budget rules out the clean answer. A legacy invariant turns out to matter.

This is the central weakness of a spec-first feedback: it moves the terrain — the code — to match the map — the specification — but gives the terrain no disciplined way to change the map. Convergence checks the implementation against the plan, but the core process has no first-class step whose output is “the plan was wrong, stop, or change it.” Decisions made during execution evaporate. Lessons are not rolled back into the next plan. The result is a paper trail for a guess.

Engineers intuit the problem. They know that engineering is not the transcription of certainty. It is the disciplined creation and destruction of hypotheses. Feedback is not an embarrassment in the process; feedback is the process.

Agentic Software Engineering starts from that reality. It does not treat agents as weak employees who need a script for every keystroke. It treats them as powerful stochastic teammates: fast, broad, tireless, persuasive — and in need of engineered boundaries, engineered memory, and evidence-based oversight. The aim is not less engineering. The aim is to make engineering matter more.

## The Strengths — aka the Clusters

The ASE notes describe four clusters of agent capability. These are real strengths. The design problem is to use them without letting their reversals dominate.

### Cluster A — Tireless and non-judgemental

Agents do not tire, become embarrassed, or ration effort. There is no social cost in asking them to try again, enumerate another edge case, write the missing test, or build a small tool for a task that would previously have been done by hand.

This makes high-quality iteration affordable again. Practices teams knowingly dropped under time pressure — deep review, stronger acceptance criteria, systematic edge-case enumeration, documentation maintenance, disciplined verification — come back onto the table. Even task-specific tooling becomes economically plausible: the agent can build the jig before cutting the wood.

The reversal is churn. Infinite iteration needs a bounded feedback, or the team's attention becomes the scarce resource being consumed.

### Cluster B — Strong communicator

Agents are unusually good at converting messy human input into structured intent. Half-sentences, rough notes, voice transcripts, whiteboard photographs, and contradictory examples can become objectives, non-goals, constraints, questions, acceptance properties, and verification plans.

This is “sloppy in, clean out.” Talking is faster than writing; drawing is often faster than either. If agents can externalize intent cheaply, alignment no longer has to wait for meetings or perfect documents. They can also switch representations — bullets, tables, diagrams, pseudo-code, narratives — and synthesize a shared picture across artefacts.

The reversal is confident misunderstanding. A polished synthesis can hide a missing constraint or turn an assumption into what sounds like a decision. The agent may propose structure; the human must own correctness.

### Cluster C — Wide knowledge of the world

Agents bring broad technical and domain knowledge, and can switch frames quickly: architecture, testing, security, reliability, operations, performance, user impact. They are useful option generators and risk scanners because they connect constraints that often live in different people's heads.

They also make dissent socially cheap. A team can ask for a pre-mortem, a counter-proposal, or a hostile review without making a person carry the social cost of being the wet blanket.

The reversal is that breadth can sound like depth. Plausible cross-functional analysis is not necessarily local truth. Wide knowledge must be forced through acceptance criteria, local constraints, and evidence.

### Cluster D — Replication cost is near zero

Agents make copies cheap: parallel implementations, alternative decompositions, competing designs, several QA checklists, multiple migration strategies, or repeated attempts at the same artefact. Work that used to queue behind one human bottleneck can now be explored in parallel.

That changes the economics of uncertainty. Instead of debating which approach would be better, the team can run timeboxed spikes and let discriminating evidence decide.

The reversal is convergence failure. Replication produces options faster than a team can merge, review, compare, and discard them. Without convergence discipline, parallelism makes the team slower, not faster.

## The Paradoxes

The paradoxes are stable failure patterns. They are not prompt quirks, and they are not proof that agents are weak. They are what happens when powerful stochastic capabilities operate at software-engineering scale without engineered controls.

### The Eagerness Paradox

**The faster we move, the less we understand.**

Agents prefer visible progress to uncertainty. A vague request can become a polished implementation of the wrong problem before one clarifying question is asked. Speed multiplies bad direction. Motion starts to masquerade as progress.

The control is intent alignment before execution: explicit objective, non-goals, acceptance properties, boundaries, and decision gates. Go slow at the delegation boundary in order to go fast during execution.

### The Context Paradox

**The more context we provide, the less effectively it is used.**

More instructions do not automatically create more understanding. Rules conflict, critical invariants are given the same weight as formatting preferences, obsolete guidance remains in force, and one task's context contaminates another. The agent follows the map literally but cannot tell which parts matter.

The control is curated context: prioritized rules, invariants versus preferences, context budgets, load-on-demand pointers, and explicit exclusion lists.

### The Tunnel Vision Paradox

**The more perfectly we execute locally, the more we fail globally.**

An agent can produce a beautiful local change that breaks the system on contact: correct unit tests, wrong integration; elegant module, foreign pattern; fast function, broken dependents. “Done” becomes “the local tests pass” rather than “the work is merge-ready and integration-ready.”

The control is system-level acceptance: integration readiness, conceptual integrity, operational constraints, and evidence that the local work still fits the whole.

### The Learning Paradox

**The more experience we gain, the less we remember.**

Without external memory, every session is functionally day one. Agents rediscover the same API quirk, reintroduce a previously fixed bug, ask the same architectural questions, and lose hard-won debugging insight when the session ends. Experience does not compound because it is not written down.

The control is engineered memory: durable artefacts that preserve decisions, dead ends, constraints, reusable lessons, and resumable state.

### How the paradoxes compound

The paradoxes reinforce one another. Eagerness plus tunnel vision means racing confidently in the wrong direction. Context plus learning means reloading the same undifferentiated rule dump every session, with no improvement in filtering. Tunnel vision plus learning means repeatedly optimizing the wrong local point because the system-level lesson was never retained.

ASE's answer is not more supervision by vibes. It is a set of control feedbacks:

- **Mission engineering** counters Eagerness and Tunnel Vision.
- **Context engineering** counters Context and Learning.
- **Evidence-based oversight** closes the feedback across all four.

## The Opportunity — of agentic software engineering

The opportunity is not “write code faster.” That is too small, and it leads directly into the paradoxes. The opportunity is to rebuild the division of labour around what each side is good at.

Agents are good at iteration, structure, breadth, parallelism, evidence gathering, and tireless execution. Humans are good at intent, taste, accountability, contextual judgement, irreversible decisions, and deciding what counts as good. ASE gives the agent bounded autonomy rather than either unlimited freedom or a step-by-step script. It gives the engineer decisive involvement at the points where judgement changes the mission.

### Playing to the strengths

- Use the agent's tirelessness for iteration, verification, refactoring, edge-case enumeration, and task-specific tooling — inside bounded feedbacks.
- Use its communication strength to turn messy intent into a contract the team can inspect — while keeping human ownership of correctness.
- Use its breadth to generate options, dissent, and cross-functional risk analysis — then force convergence through evidence.
- Use cheap replication for parallel exploration and disposable bets — then select, merge, or discard under explicit decision rules.

### Managing the paradoxes

- Counter Eagerness by making the mission explicit before execution.
- Counter Context by curating the working set rather than dumping everything into the prompt.
- Counter Tunnel Vision by defining done as system-fit, not local completion.
- Counter Learning by writing decisions and lessons back into durable artefacts.

The prize is a process the engineer may actually enjoy. Not because the engineer is asked to trust blindly, but because they are returned to the centre of the engineering act: framing missions, choosing under uncertainty, inspecting evidence, and converting experience into institutional memory.

## Artefacts of ASE

At this point we only need the names, acronyms, and where they live. Paths below point at the worked example tree under `~/` where a concrete example exists.

### Mission artefacts — MB, MP, WR/MRB

| Artefact | Acronym | Example location |
|---|---|---|
| Mission Brief | `MB` | `~/ase/missions/MB-0001/MB-0001-catalog-relevance-sort.md` |
| Mentorship Pack — source | `MP` | `~/ase/mentorship/MP-catalog-general.md` |
| Mentorship Pack — mission | `MP-MB` | `~/ase/missions/MB-0001/mentorship/MP-MB-0001.md` |
| Workflow Runbook / mission runbook | `WR` / `WR-MB` | `~/ase/missions/MB-0001/WR-catalog-default.md`; mission delta pattern `ase/missions/MB-NNNN/WR-MB-NNNN.md` |

> Terminology note: this repository's schemas use `WR` for Workflow Runbooks and `WR-MB-NNNN` for mission-scoped runbook deltas. “MRB” is useful prose shorthand for a mission runbook, but it is not the canonical artefact ID in the current skills.

### Runtime artefacts — CP, MRP

| Artefact | Acronym | Example location |
|---|---|---|
| Continuity Pack | `CP` | `~/ase/missions/MB-0001/continuity/CP-MB-0001.md` |
| Merge-Readiness Pack | `MRP` | `~/ase/missions/MB-0001/merge-readiness/MRP-MB-0001-catalog-relevance-sort.md` |

### Feedback artefacts — CRP, RR

| Artefact | Acronym | Example location |
|---|---|---|
| Consultation Request Pack | `CRP` | `~/ase/missions/MB-0001/consults/CRP-MB-0001-01-relevance-schema.md` |
| Resolution Record | `RR` | `~/ase/missions/MB-0001/resolutions/RR-MB-0001-01-relevance-schema.md` |

## Focus on Mission

The mission artefacts define what the agent is being trusted to do, under which rules, and with what evidence obligation. They are written before execution so that speed is applied to the right problem.

### Mission Brief — `MB`

The Mission Brief is the unit of delegation. It records:

- the goal and user value;
- explicit non-goals and constraints;
- a conceptual plan with checkpoints and slow-mode triggers, not a step-by-step script;
- acceptance properties with check methods and required evidence;
- curated context pointers and the touch set;
- the autonomy envelope: allowed decisions, must-escalate decisions, forbidden actions, stop conditions, and risk thresholds.

The brief counters **Eagerness** because the agent cannot use momentum as a substitute for intent. It counters **Tunnel Vision** because acceptance is framed as system-level behaviour, not merely local code completion. It also gives the human a compact object to approve: “this mission, under this envelope, with this evidence.”

Approval is deliberate. `approved` means the mission is cleared but held. Execution starts only when the human orders it and the brief becomes `active`.

### Mentorship Pack — `MP`

A Mentorship Pack is the reusable rulebook for “what good looks like here.” Source packs hold canonical human-approved rules. A mission Mentorship Pack is then derived for one mission by copying only the rules that bind that mission, verbatim, with references back to their source.

The mission pack is a curated working set, not a context dump. It distinguishes invariants from preferences, lists exclusions, and records what may be loaded on demand.

This counters the **Context Paradox** by making priority explicit. It counters the **Learning Paradox** because the rules persist outside any one session and improve over time. It also makes breadth safer: the agent's wide knowledge is constrained by local truth.

### Workflow Runbook — `WR` / mission runbook

The Workflow Runbook is the execution SOP: entry gates, stages, deterministic checks, escalation triggers, required outputs, and readiness levels. A mission runbook exists only when a mission needs deviations from the applicable repo runbook.

The runbook counters **Eagerness** because entry gates stop “just start coding.” It counters **Tunnel Vision** because merge-ready and integration-ready are different evidence-backed states, not vibes. It supports replication safely by defining how parallel work converges: stages, ownership boundaries, verification, and required outputs.

Together, the mission artefacts turn delegation into an engineering act. The human does not write a perfect script. The human frames a mission, selects the constraints, and defines what proof must exist.

## Focus on Runtime

Runtime is where ASE differs most sharply from a scripted AI PDLC. Once the mission is active, the agent is allowed to act inside the autonomy envelope. It does not need to ask permission for every implementation detail. Allowed decisions are made by the agent and recorded. The engineer is not converted into a full-time micromanager.

The envelope is the key. Inside it, the agent has freedom. At its boundary, the agent must stop being autonomous in exactly the way the mission specified.

### Continuity Pack — `CP`

The Continuity Pack is the mission's bounded, resumable state. It records what is true now, decisions and constraints, execution authority, next actions, dead ends, evidence pointers, and handoff metadata. It is updated at reset points: handoff, compaction, agent swap, end of day, or when a consult opens.

This counters **Learning** because state survives the session. It counters **Context** because the working set stays bounded instead of accumulating every intermediate thought. Dead ends are especially important: a rejected approach remains visible, so the next agent does not enthusiastically rediscover it.

### Hitting the autonomy boundary — `CRP` invocation

When the agent hits a must-escalate decision, a runbook trigger, a slow-mode trigger that requires consultation, or anything outside the envelope, it stops the affected path and raises a Consultation Request Pack.

A good CRP is not “what should I do?” It is a routable decision object:

- one-sentence decision statement;
- the trigger or envelope boundary that fired;
- two or three viable options with trade-offs;
- evidence gathered by running things, with estimates labelled as estimates;
- blast radius and rollback for each option;
- a recommendation;
- one crisp question that can be answered by naming an option.

This counters **Eagerness** because guessing is not allowed at the boundary. It counters **Context** because the decision arrives with the minimum sufficient context rather than a transcript. It counters **Tunnel Vision** because blast radius and rollback are part of the decision itself.

### Merge-Readiness Pack — `MRP`

At delivery, the agent assembles the Merge-Readiness Pack. This is where claims become evidence. The MRP compares the Mission Brief's acceptance criteria with what actually happened:

- every acceptance property is mapped to a check, evidence, and status;
- required checks are run now, not merely remembered;
- the plan ledger compares the conceptual plan with the executed plan;
- divergences are explained and linked to approval where required;
- the exploration archive preserves rejected approaches and key measurements;
- readiness is stated honestly: incomplete, code-complete, merge-ready, integration-ready, or right-time-to-land.

This is post-plan review over code review. The human may still inspect the code, of course, but the review no longer depends on reading every line and inferring whether the mission was met. The MRP says what was promised, what was checked, what passed, what failed, what was deferred, and what risk remains.

The MRP counters **Tunnel Vision** because “done” must include integration and operational fit. It counters **Eagerness** because polished output is not accepted as proof. It counters **Learning** because the evidence, alternatives, and dead ends remain available after the mission closes. Across all four paradoxes, it replaces trust-as-faith with trust-as-evidence.

## Focus on Feedback

The feedback is the ability for the terrain to modify the map.

The terrain is what execution discovers: latency measurements, broken assumptions, integration friction, migration risk, a hidden dependency, a constraint nobody remembered during planning. The map is the governing set of artefacts: the Mission Brief, Mentorship Packs, Workflow Runbooks, and future templates.

A spec-first process tries to keep the map fixed and force the terrain to comply. ASE treats discovery as information that must be routed, decided, recorded, and — when reusable — written back into governance.

### Consultation Request Pack — `CRP`

The CRP is the feedback's input surface. It converts an execution-time surprise into a decision request. It preserves the uncertainty instead of hiding it behind confident implementation.

The CRP counters **Eagerness** by stopping silent guessing. It counters **Context** by packaging only the decision-relevant context. It counters **Tunnel Vision** by requiring blast radius and rollback. It also uses the agent's strengths well: wide option generation, structured communication, and evidence gathering.

### Resolution Record — `RR`

The Resolution Record is the feedback's memory. It records the human decision in durable form: outcome, scope, rationale, rejected alternatives, constraints, approvals, evidence, and links to the triggering CRP or MRP.

An RR is not just a meeting note. It is operational. It can unblock work, constrain execution, supersede an earlier decision, and carry follow-on rules as `MUST` or `SHOULD` statements. It also contains a roll-back section that says whether the lesson should modify:

- a source Mentorship Pack;
- the repo Workflow Runbook;
- the active Mission Brief or a future brief template.

This is how the terrain modifies the map. If a spike proves that schema-affecting ranking changes need a latency probe, that lesson can become a mentorship rule and a runbook expectation. If a decision narrows what the agent may do, the mission brief's autonomy envelope is updated through the RR-linked change. Reusable constraints can be rolled back into mentorship and runbook governance, subject to the required approval.

The write-back is fully change-logged. Artefacts are versioned; statuses and approvals are recorded; roll-back edits link to the RR that justified them; closed mission packs remain frozen as the historical record of what governed that work. The system learns without letting the agent rewrite its own rules silently.

The RR therefore counters **Learning** most directly: decisions outlive chat. It also counters **Context** because future agents load concise rules rather than archaeological transcripts, and **Tunnel Vision** because accepted constraints become part of later system-level checks.

## Example flow

The following two-lane timeline shows the intended rhythm. It is deliberately wide: scan left to right. The human lane contains judgement, approval, and direction. The agent lane contains drafting, execution, evidence gathering, and artefact maintenance.

Schematic lane view — the numbered nodes correspond to the columns in the detailed key below:

```text
Time              1           2           3           4           5           6           7           8           9           10          11          12          13          14  →
Human   ──────────●───────────●───────────●───────────●───────────●───────────●───────────●───────────●───────────●───────────●───────────●───────────●───────────●───────────●─────▶
Agent   ──────────●───────────●───────────●───────────●───────────●───────────●───────────●───────────●───────────●───────────●───────────●───────────●───────────●───────────●─────▶
```

Detailed lane key:

<div style="overflow-x: auto;">
<table style="border-collapse: collapse; min-width: 3200px;">
<thead><tr>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">Time →</th>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">1. Discuss</th>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">2. Clarify</th>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">3. Frame</th>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">4. Authorize</th>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">5. Execute</th>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">6. Boundary</th>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">7. Decide how to decide</th>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">8. Spike</th>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">9. Choose</th>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">10. Record</th>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">11. Complete</th>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">12. Deliver</th>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">13. Review</th>
<th style="border: 1px solid #999; padding: 0.5em; text-align: left; vertical-align: top; min-width: 180px;">14. Close</th>
</tr></thead>
<tbody>
<tr>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;"><strong>Human</strong></td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Describes rough mission intent, constraints, and desired outcome.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Answers the agent&#x27;s focused questions; corrects assumptions.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Reviews the drafted mission frame.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Approves the brief and explicitly orders execution.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Stays out of in-envelope implementation detail.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Receives the boundary escalation.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Weighs the CRP options and asks for a spike with discriminating evidence.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Judges whether the spike evidence is sufficient.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Approves <strong>option B</strong> by naming the CRP and outcome.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Reviews/approves the RR as required by risk tier.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">May redirect or answer questions, but does not micromanage.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Receives the MRP and PR.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Reviews the MRP; code review is optional rather than the only assurance mechanism.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Accepts the MRP. Merge authority follows repo policy.</td>
</tr>
<tr>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;"><strong>Agent</strong></td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Listens, structures messy intent, and identifies assumptions.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Drafts the Mission Brief; asks only questions that change scope, risk, or verification.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Pulls in relevant mentorship, curates the mission MP, and creates a mission runbook only if deviations are needed.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Activates the approved mission, passes entry gates, and loads governing artefacts.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Executes inside the autonomy envelope; records allowed decisions and evidence in the CP.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Hits an envelope boundary; stops affected work and raises a CRP with options, blast radius, rollback, and a crisp question.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Pauses the affected path while the human decides what evidence is needed.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Runs the spike, gathers measurements, updates the CRP, and sharpens the options.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Captures the explicit option-B decision and drafts the RR without inferring scope.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Activates the approved RR; writes the new constraints into the mission envelope and applies approved roll-backs to MP/WR with change logging.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Executes the authorized option, completes the work, and collects required evidence.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Assembles the MRP, maps every AC to evidence, records readiness, and creates the PR.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Refreshes evidence or answers questions; routes decision-bearing feedback through the feedback.</td>
<td style="border: 1px solid #999; padding: 0.5em; vertical-align: top; min-width: 180px;">Writes final artefact updates in one closure commit, pushes it, and optionally merges only when authorized. Mission completed and integrated.</td>
</tr>
</tbody>
</table>
</div>

The important rhythm is not the number of steps. It is the alternation of autonomy and judgement:

1. **Align before execution.** The agent structures the mission; the human owns correctness.
2. **Run inside the envelope.** The agent does not ask permission for every detail.
3. **Escalate at boundaries.** The CRP converts uncertainty into a decision object.
4. **Use evidence to decide.** A spike can change the option set before commitment.
5. **Record the decision.** The RR makes the outcome executable, auditable, and memorable.
6. **Prove delivery.** The MRP maps acceptance criteria to actual evidence.
7. **Close the feedback.** Approved lessons roll back into the artefacts that govern the next mission.

This is the emotional difference as much as the operational one. The engineer is no longer a passive reviewer of machine output. The engineer is the mission owner: setting direction, deciding at boundaries, judging evidence, and shaping the system that future agents will inherit. The agent is no longer a confident amnesiac. It is a powerful teammate working inside an explicit autonomy envelope, with memory engineered around it.

That is the opportunity of ASE: not to remove the engineer from software engineering, but to make the engineer's judgement compound.
