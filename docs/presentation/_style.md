# Interactive Web Presentation Style Brief: "Terminal-Editorial Dark"

This style brief codifies the visual design system, interactive shell, conversational tone, and **9 distinct slide archetypes** used in *Agentic Software Engineering: Trust, Autonomy, and Evidence*. Use this document as a prompt specification or design reference when generating new single-file HTML/CSS/JS interactive decks.

---

## 1. Core Aesthetic & Brand Vibe

- **Theme Concept:** **Terminal-Editorial Dark** — blends the precision and structural clarity of a developer CLI/dashboard with the warm, lively, conversational pacing of an engineering workshop.
- **Audience & Tone:** Built for technical practitioners and engineering leads. Speaks *with* the room rather than lecturing *at* it. Uses crisp aphorisms, honest trade-offs, and micro-interactions to keep attention active.
- **Single-File Architecture:** Delivered as one self-contained `.html` file using Tailwind CSS (via CDN) + Google Fonts (`Inter` and `JetBrains Mono`) + vanilla ES6 JavaScript for zero-dependency portability.

---

## 2. Design Tokens & Visual System

### Color Palette
| Token Name | Hex | Tailwind / Usage | Semantic Role |
| :--- | :--- | :--- | :--- |
| **Obsidian** | `#0B0F17` | `bg-obsidian` | Primary canvas background & sticky chrome bars |
| **Slate Card** | `#131A26` | `bg-slatecard` | Elevated card containers and interactive panels |
| **Slate Border** | `#232F42` | `border-slateborder` | Default 1px structural borders |
| **Cyan Accent** | `#38BDF8` | `cyanaccent` / `cyan-400` | Primary interactive focus, Agent Lane, Mission framing |
| **Emerald Accent** | `#34D399` | `emeraldaccent` / `emerald-400` | Positive controls, Human Lane, verified outcomes, `FIN!` |
| **Amber Accent** | `#F59E0B` | `amberaccent` / `amber-400` | Runtime state, warnings, Continuity Packs, Speaker Notes |
| **Coral / Rose Accent** | `#FB7185` | `coralaccent` / `rose-400` | Failure modes, paradoxes, "evil twins", `BOUNDARY HIT!` alerts |
| **Violet Accent** | `#A78BFA` | `violetaccent` / `violet-400` | Secondary categorization, Mob / Mission Party tags |

### Background & Surface Treatment
- **Ambient Terminal Grid (`.bg-terminal-grid`):** Combines subtle 36px `1px` rgba grid lines (`rgba(255,255,255,0.025)`) with dual radial glows (top-left cyan at 8% opacity, bottom-right amber at 7% opacity).
- **Card Elevation:** Rounded-2xl (`1rem`) containers with `1px` (or `2px` when active) borders, subtle translucent fills (`bg-slate-900/90` nested inside `bg-slatecard`), and soft colored glow shadows on active states.

### Typography
- **Display & Body (`Inter`):** Bold/Extrabold tight-tracked headings (`tracking-tight`), high-contrast `#FFFFFF` titles, and `#CBD5E1` (`slate-300`) body copy.
- **Metadata, Badges & Code (`JetBrains Mono`):** Used for section kickers (`// SECTION_TITLE`), keyboard shortcut badges (`<kbd>`), step counters, file paths, and status pills.

---

## 3. Deck Shell & Navigation Chrome

Every deck built in this style includes a fixed `100vh` viewport shell (`overflow-hidden` on `body`, scrollable `#deckStage` with safe auto-margin vertical centering so tall slides never clip at the top):

1. **Top Progress Bar:** `6px` (`h-1.5`) gradient bar (`cyan-400 → emerald-400 → amber-400`) tracking percentage completion.
2. **Sticky Header:** Left-aligned status pill (`● DECK // TAG` with pulsing green dot) + uppercase mono section indicator; right-aligned **Slides Overview (`M`)**, **Speaker Notes (`S`)**, and **`Current / Total`** slide counter.
3. **Collapsible Speaker Notes Drawer:** Toggled via `S` or header button; displays conversational presenter talking points (`<aside class="speaker-note hidden">`) synced per slide.
4. **Slide Jump Overview Modal:** Full-screen blurred overlay (`M` or header button, dismissed via `ESC`) rendering a 3-column grid of clickable slide cards.
5. **Sticky Footer:** Keyboard legend (`← → Navigate`, `S Notes`, `M Overview`) on the left; `Previous` and high-contrast `Next →` buttons on the right, plus touch-swipe support (`> 55px` horizontal delta).

---

## 4. Defined Slide Styles (The 9 Archetypes)

When structuring a new presentation in this style, assign each slide one of the following **9 defined layouts**:

### Style 01: Hero Title + Live Room Icebreaker Poll
- **Best for:** Slide 1 (Opening).
- **Anatomy:**
  - Top mono audience pill (`// FOR [TARGET AUDIENCE]`).
  - Extrabold multi-line headline with a 3-stop horizontal gradient highlight (`cyan → emerald → amber`) and a punchy 1-sentence subtitle.
  - **Interactive Poll Widget:** A `slatecard` box containing 3 clickable option cards (`grid-cols-1 sm:grid-cols-3`), each with an emoji icon, short relatable persona title, 1-line description, live animated percentage bar, and vote counter + `Reset` link.
- **Reference:** Slide 1 (*Title: Trust, Autonomy, and Evidence*).

### Style 02: Dual-Column Diagnostic Split ("Symptoms & Root Flaw")
- **Best for:** Problem framing, current-state critiques, and contrasting two sides of a broken status quo.
- **Anatomy:**
  - Section kicker + bold headline + 1-sentence framing lead.
  - Two equal-height cards (`grid-cols-1 md:grid-cols-2`).
  - **Left Card:** Enumerated pain points using red/coral `×` markers and a bottom mono pull-quote box.
  - **Right Card:** Narrative explanation of the structural flaw, a highlighted rose/coral callout box (`Central Weakness:`), and a bottom split summary bar with a bold punchline badge.
- **Reference:** Slide 2 (*The Grey Cloud: Waterfall with Better Typography*).

### Style 03: Manifesto Quote Hero + 3-Pillar Reframe Grid
- **Best for:** Pivotal thesis statements, paradigm shifts, and core principles.
- **Anatomy:**
  - **Top Hero Card:** Gradient-backed `slatecard` with subtle cyan border containing an oversized blockquote (`text-xl sm:text-3xl font-bold`) with two color-highlighted key phrases (`cyan-400` and `emerald-400`).
  - **Bottom 3-Column Strip (`grid-cols-1 md:grid-cols-3`):**
    1. *Not This (`×` in rose)* — the anti-pattern.
    2. *This (`✓` in emerald)* — the new mental model.
    3. *The Goal (`★` in amber)* — the overarching objective.
- **Reference:** Slide 3 (*Reframing the Teammate*).

### Style 04: Interactive 4-Tab Selector + Asymmetric Detail Split
- **Best for:** Exploring 4 capabilities, pillars, or concepts where each item pairs a primary strength with a corresponding risk/trade-off.
- **Anatomy:**
  - **Top Selector Row (`grid-cols-2 lg:grid-cols-4`):** 4 clickable cards with color-coded `border-2` active states (`cyan`, `emerald`, `amber`, `violet`), mono code label, bold title, and 1-line subtitle.
  - **Dynamic Detail Panel (`grid-cols-1 md:grid-cols-12`):**
    - *Left (`md:col-span-7`):* Positive badge (`SUPERPOWER`), italic tagline, title, and `+` bulleted list.
    - *Right (`md:col-span-5`):* Contrasting tinted card (`bg-rose-950/30 border-rose-500/40`) detailing the failure mode/reversal and a bottom design rule footer.
- **Reference:** Slide 4 (*Four Capability Clusters and Their Reversals*).

### Style 05: Interactive 4-Tab Selector + Symmetric Dual-Panel + Bottom Callout Bar
- **Best for:** Failure modes, paradoxes, or risks paired directly with their structural mitigations, capped by a cross-cutting summary strip.
- **Anatomy:**
  - **Top Selector Row (`grid-cols-2 lg:grid-cols-4`):** 4 clickable cards with `aria-pressed` state, active colored borders, and concise 1-line aphorism previews.
  - **Dynamic Symmetric Split (`grid-cols-1 md:grid-cols-12`):**
    - *Left (`md:col-span-6`):* Rose-tinted **Failure Mode** panel with badge, title, italic aphorism, and `×` bullet points.
    - *Right (`md:col-span-6`):* Emerald-tinted **Engineered Control** panel with control-loop tag, title, `✓` bullet points, and bottom guardrail summary.
  - **Bottom Compounding Callout Bar:** Single-row `bg-slate-900/90` bar summarizing how high-level controls map across the 4 items.
- **Reference:** Slide 5 (*The Four Paradoxes: Stable Failure Patterns*).

### Style 06: Cause-and-Effect Split ("Multipliers vs. Control Loops")
- **Best for:** Explaining how problems compound together and how a multi-layered architecture counters them.
- **Anatomy:**
  - **Left Column (`lg:col-span-6`, rose border):** 3 stacked compact cards (`bg-slate-900/90`) illustrating pairwise failure combinations (`A + B`).
  - **Right Column (`lg:col-span-6`, emerald border):** 3 color-coded numbered control loop cards (`cyan`, `amber`, `emerald`), each pairing a bold title with a right-aligned pill badge showing which failures it neutralizes.
- **Reference:** Slide 6 (*Paradoxes Compound—So Controls Must Be Engineered*).

### Style 07: Comparative Division-of-Labour Bridge
- **Best for:** Comparing two roles, actors, or systems (e.g., Agent vs. Human, System A vs. System B) separated by a central boundary concept.
- **Anatomy:**
  - 11-column responsive grid (`grid-cols-1 md:grid-cols-11 items-center`):
  - **Left Actor (`md:col-span-5`, cyan border):** Role icon + header, `▸` capability list, and bottom boundary rule footer.
  - **Center Bridge (`md:col-span-1`):** Compact pill badge (`BOUNDED AUTONOMY`) acting as the fulcrum between the two columns.
  - **Right Actor (`md:col-span-5`, emerald border):** Role icon + header, `▸` responsibility list, and bottom boundary rule footer.
- **Reference:** Slide 7 (*The Opportunity Isn't "Write Code Faster"*).

### Style 08: 3-Column Taxonomy / Artefact Catalog
- **Best for:** Introducing a system's building blocks, file taxonomy, or multi-stage toolkit without overwhelming the viewer.
- **Anatomy:**
  - 3 equal columns (`grid-cols-1 lg:grid-cols-3`), color-coded by lifecycle phase (`cyan` = Before, `amber` = During, `emerald` = Feedback/After).
  - Each column header features an uppercase phase label and right-aligned subtitle.
  - Inside each column: stacked sub-cards (`bg-slate-900/90`) containing a bold name, acronym pill badge, 1–2 line description, and a truncated monospace example filepath (`<code>`).
- **Reference:** Slide 8 (*Meet the Cast: The 7 Core Artefacts of ASE*).

### Style 09: Segmented Tabbed Deep-Dive Panel
- **Best for:** Deep-diving into 3 closely related artefacts or sub-processes while keeping each view spacious and readable.
- **Anatomy:**
  - Header row with title on the left and a segmented pill switcher (`bg-slate-900 p-1 rounded-xl`) on the right.
  - Single expansive `slatecard` panel displaying:
    - Uppercase mono badge + bold subtitle.
    - 2x2 grid (`grid-cols-1 sm:grid-cols-2 gap-3`) of structured key-value cards (`label` + `text`).
    - Full-width tinted callout banner at the bottom summarizing the key takeaway or rule.
- **Reference:** Slide 9 (*Mission Artefacts*) and Slide 10 (*Runtime Artefacts*).

### Style 10: Horizontal Flow Pipeline (Input &rarr; Processing &rarr; Write-Back)
- **Best for:** Illustrating how information or feedback transforms across stages in a closed loop.
- **Anatomy:**
  - 11-column horizontal flow (`3 cols → 1 col arrow → 4 cols → 1 col arrow → 2 cols`) that collapses vertically on mobile (`→` switches to `↓`).
  - **Stage 1 (`amber`):** Input surface card with concrete quoted example snippet at the bottom.
  - **Stage 2 (`emerald`):** Core operational record card with bolded bullet attributes and version ID footer.
  - **Stage 3 (`cyan`):** Downstream governance/roll-back card with bulleted targets and auditability note.
- **Reference:** Slide 11 (*How the Terrain Modifies the Map*).

### Style 11: Interactive Synchronized Dual-Track Horizontal Timeline
- **Best for:** Walking step-by-step through an end-to-end workflow where two actors (e.g., Human & Agent) alternate control over many steps.
- **Anatomy:**
  - **Header Controls:** `← Prev Step`, active step & turn-direction badge (`Step X / N — Label (Actor → Actor)`), and `Next Step →`.
  - **Pinned Left Column:** Fixed header column displaying coloured actor avatars (`🧠` Human Lane on top, `🤖` Agent Lane on bottom) with a drop shadow separating them from the scrolling tracks.
  - **Synchronized Dual Tracks (`track-strip` with `cubic-bezier(0.22, 1, 0.36, 1)`):**
    - Clicking any step card or using Prev/Next smoothly translates both tracks horizontally so the active step aligns left while leaving a `~62px` clickable overspill of the previous step.
    - **Turn & Entry Arrows:** Vertical handoff badges (`↓` / `↑`) between lanes show who initiates (`1st` vs `2nd`); `90°` right-pointing entry arrows (`→`) indicate where control enters from the previous step.
    - **Milestone Dividers & Alerts:** Supports vertical dashed milestone dividers (e.g., `Continuity Pack` handoffs), dotted red alert cards with animated `📢 BOUNDARY HIT!` badges, `🎉 MOB` tags, and a closing `FIN!` banner spanning both lanes.
  - **Dynamic Context Strip + Beat Summary:** A live info bar beneath the tracks updates with step-specific notes and checkpoint tags, paired with a bottom macro-rhythm strip.
- **Reference:** Slide 12 (*The 14-Step Two-Lane Rhythm*).

### Style 12: Synthesis Hero + 3-Pillar Takeaways + Table Discussion Prompt
- **Best for:** Closing slides that synthesize emotional/operational impact and transition smoothly into live Q&A.
- **Anatomy:**
  - **Top Synthesis Banner:** Gradient-backed hero card (`emerald-500/35` border) summarizing the core transformation.
  - **3 Numbered Pillar Cards (`01 //`, `02 //`, `03 //`):** Crisp 2-line summaries of the deck's three core themes.
  - **Interactive Discussion Prompt Bar:** Warm amber-tinted callout box (`💬 Table Discussion`) posing an open question to the audience alongside a `↺ Restart Deck` button.
- **Reference:** Slide 13 (*Closing: Making Engineering Judgement Compound*).

---

## 5. Checklist for Generating New Decks in This Style

- [ ] **Single-File Output:** Keep all HTML, Tailwind config, custom CSS, and JS state inside one `.html` file.
- [ ] **Viewport Safety:** Never clip tall slides—use `margin-top: auto; margin-bottom: auto` inside an `overflow-y-auto` stage and reset `scrollTop = 0` on every slide transition.
- [ ] **Keyboard & Touch Parity:** Support `ArrowLeft`, `ArrowRight`, `Space`, `S` (Notes), `M` (Overview), `Escape`, and mobile horizontal touch swipes.
- [ ] **Conversational Speaker Notes:** Include an `<aside class="speaker-note hidden">` inside every `<section class="slide">` written in first-person, natural spoken cadence.
- [ ] **Visual Rhythm:** Alternate slide archetypes across the deck (avoid placing two identical layouts back-to-back) so every slide transition feels purposeful and engaging.