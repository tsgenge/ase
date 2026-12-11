*Below suggestions from agent*

The skill already requires a three-line chat notify after raising a CRP — that is easy to miss if the engineer is away from the pane or a subagent keeps going. Within Cursor, treat notification as a layer on top of the pack + Continuity Pack, not a replacement.

## Recommended stack (hardest to miss → useful backup)

### 1. Forced turn-stop + structured ask (in-chat, highest reliability)

Tighten `ase-consultation-request` so raising a CRP is a hard stop:

- Write the CRP, add its ID to Continuity Pack `pending_consults` / `reset_reason: consult-pending`
- End the turn with only the three-line summary (ID + target role, urgency, question) and a path `@` mention
- Do not continue other work on the blocked path

If you have AskQuestion / a similar UI prompt available in that session, use it for the option choice so the engineer must click/select. Chat text alone scrolls away; a blocking prompt does not.

### 2. Hook on CRP file write → OS toast (works even if they left the chat)

Project hook on `afterFileEdit` matching `**/consults/CRP-*.md` (and optionally Continuity Pack when `pending_consults` changes):

- Parse frontmatter: `id`, `target_role`, `urgency`, `title`
- Fire a Windows toast (PowerShell / BurntToast) or [cursor-notify](https://github.com/nathan-folsom/cursor-notify)-style notification
- Title like `CRP-MB-0001-01 BLOCKING → Tech lead` so it shows outside Cursor

This is the best “can’t miss accidentally while coding elsewhere” option that stays local to Cursor’s hook system.

### 3. `stop` / `subagentStop` escalation (for agents and Task sub-agents)

- `stop`: if any open CRP exists for the active mission, OS-notify and/or return a `followup_message` that re-surfaces the three-line consult (capped by `loop_limit`)
- `subagentStop`: if the subagent modified a `consults/CRP-*` file, return `followup_message` so the parent agent must present the CRP to the engineer instead of silently continuing

That closes the gap where a subagent raises a consult and the parent never puts it in the engineer’s face.

### 4. Session reopen reminder

`sessionStart` hook: scan `ase/missions/**/consults/` for `status: open` (or Continuity Pack `pending_consults` is non-empty) and inject `additional_context` like “Open consults: CRP-MB-0001-01 (blocking) for Alex — decide before resuming.” New chats cannot accidentally resume past an open gate.

### 5. Soft gate on further work

`preToolUse` / `beforeShellExecution`: if any CRP listed in Continuity Pack `pending_consults` is `blocking`, deny (or `ask`) tools that look like continuing the blocked path (migrations, feature implementation). Pair with a clear `user_message`: “CRP-MB-0001-01 is open; answer it first.” Miss-prevention via friction, not just a toast.

### 6. Async mailbox outside the pane (team / away-from-desk)

Still Cursor-practical, but not “in view of the IDE”:

- Draft PR or commit that only adds the CRP → shows in Source Control / PR review
- Cursor Automation on push/PR of `consults/CRP-*.md` → Slack/Linear to `target_role`
- Enable Cursor desktop + sound notifications for agent finished / needs input as a cheap baseline

Use this for routing to Alex when Sam is the session owner (matches the example handoff in `examples/02-feature-relevance-sort.md`).

---

## What I’d actually wire first

|Priority|Mechanism|Why|
|---|---|---|
|P0|Skill hard-stop + three-line end-of-turn|Zero infra; aligns with existing ASE mailbox|
|P0|`afterFileEdit` → Windows toast on CRP create|Hard to miss outside the chat|
|P1|`subagentStop` follow-up when CRP files changed|Sub-agents don’t swallow consults|
|P1|`sessionStart` open-CRP reminder|Survives new chats / compaction|
|P2|Blocking tool gate while `pending_consults` is non-empty|Prevents “kept coding anyway”|
|P2|Slack/PR Automation for `target_role`|Cross-person routing|

The durable artifact stays the CRP file; Continuity Pack remains the routing index. Notifications should always point at `CRP-ID`, `target_role`, `urgency`, and the crisp question — same three lines the skill already defines — so the engineer can decide from the pack alone without digging the thread.

If you want to implement next, the highest leverage pair in this repo is: skill stop-contract + a project `afterFileEdit` toast hook on `ase/missions/**/consults/CRP-*.md`.
