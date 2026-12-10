# ASE skill review — remaining items

Consistency/ambiguity review of `skills/`. Resolved so far: merge-vs-close ordering (#1), pack precedence order (#2), repo path conventions (#3), `commitAfterAseAction` visibility (#4-option A applied), `approved`/`active` lifecycle (#1-ambiguity, Option A applied), source pack `closed` status (#2-ambiguity), mission runbook `id` vs filename (#3-ambiguity, Option A applied).

## Ambiguities still to discuss

- [ ] **#4 — `pending_consult` is singular** in the Continuity Pack frontmatter, but nothing prevents two open CRPs (two triggers firing). The second would clobber the first's routing state. Options: make it a list, or declare one-consult-at-a-time as a rule.
- [ ] **#5 — "Touch set" has no template field.** Glossary defines it and `ase-mission-brief` steps 4/5 refer to "section 4 names the touch set", but MB template §4 only has "Key files / modules" and "Architectural boundaries". Add an explicit field or rename.
- [ ] **#6 — Templates hardcode `ase/missions`.** MB template frontmatter comments and CRP template `continuity_pack:` ignore a configured `missionsPath`. Switch to `<missionsPath>` placeholder.
- [ ] **#7 — README example table row 9** says "Create & Close Resolution Record, return to 5" — reads like immediate resume, but RR skill mandates stop-and-await-instruction via `pending_execution`. Fix the table wording.
- [ ] **#8 — Broken link + doc drift.** README links `./background/Spec Kit PDLC.md.md` but file is `Spec Kit PDLC.md`; "Each skill folder holds `SKILL.md` and `template.md`" but template lives at `references/template.md`.
- [ ] **#9 — Cosmetic.** MB execution steps jump 4 → "4b" → 5; MRP template `readiness` enum uses hyphens (`code-complete`) while runbook template spells levels with spaces ("Code complete").
