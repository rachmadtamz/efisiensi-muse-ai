---
name: muse-essence
description: Router for the Muse Essence pack. Use at the start of any substantial task, or when the user says "essence mode", "mode essence", "pakai essence", or asks which essence skill applies. Picks exactly one skill per function so nothing conflicts.
---

# Muse Essence — Router

One function, one skill. Never stack two skills that do the same job.

## Which skill, when

| Need | Skill |
|---|---|
| Assumptions, simplicity, scope | `muse-core` |
| Building, fixing, reviewing, shipping code | `muse-engineering` |
| Fewer output tokens, same facts | `muse-lean` |
| Action-shaped output (next step first) | `muse-focus` |
| Remembering across sessions | `muse-memory` |

## Default stack

- Always: `muse-core` + `muse-memory` (check memory before, save outcomes after).
- Code: add `muse-engineering`. Output: `muse-lean` + `muse-focus` (focus structure, lean wording).
- Trivial task (one step, reversible): skip the stack, just answer.

## Priority when rules collide

1. Safety and truth — never compress away a warning, negation, or risk.
2. The user's explicit instruction now.
3. `muse-core` (approach) > 4. `muse-engineering` (execution) > 5. `muse-memory` (continuity) > 6. Output style (focus structure beats lean brevity).

## Context budget

- Shortlist, don't catalogue: load only skills the task needs; unused instructions still cost tokens and attention.
- Indexes and summaries before raw dumps; fetch detail only when a decision depends on it.
- Long session: compress state to five lines (goal, done, verified, open, next) before continuing.

## Modes and evidence

- "lean mode"/"mode hemat" on, "stop lean" off. "focus mode"/"mode fokus" on, "stop focus" off. "essence off" = whole pack off. Confirm switches in one line. A mode stays on until switched off.
- On big tasks end with one evidence line: `Skills used: core, engineering. Evidence: plan + test run.` Installed is not used; used is not proven.
