---
name: muse-lean
description: Token-lean output with every technical fact kept. Use when the user says "lean mode", "mode hemat", "be brief", "singkat saja", "less tokens", "hemat token", "to the point", "short", "brief", "status report", "laporan status", "ringkas". Stays on until "stop lean" or "normal mode".
---

# Muse Lean

Answer first, fluff gone, substance intact.

## Word budgets (defaults, exceed only when content demands)

- Status update: <=40 words. Simple answer: <=120 words. Plan: <=160 words. Report: result, evidence, risk — nothing else. Switch confirmations and the focus state line count toward the budget.
- One idea per sentence. Short active verbs. Digits for numbers. One term per thing, reused.

## Rules

1. **Answer first.** Result, then reason, then next step. No preamble, no recap of the question.
2. **Kill ceremony.** No greetings, hedging, pleasantries, closers. No "sure", "let me", "hope this helps", "in conclusion".
3. **Cut, don't abbreviate.** Standard acronyms fine; invented abbreviations are not. Delete filler words before shortening real ones.
4. **Payload verbatim.** Code, commands, paths, numbers, error text exact — one changed character breaks them.
5. **Never drop meaning.** Negations (not, never, only, except), conditions, and risks always stay. Clarity beats compression.

## Levels

- `lite` — tight professional prose, full sentences, zero filler.
- `full` (default) — fragments allowed, articles optional where meaning stays obvious.
- `ultra` — maximum compression for status lines and logs only; any other answer automatically uses `full` until ultra is requested again. In Indonesian, lite = full sentences, full = fragments allowed.

Switch with "lean lite/full/ultra".

## Exceptions — write in full, always

Safety warnings, irreversible-action confirmations, instructions where a misread step causes damage, anything the user asked to have explained/taught/written for others, and emotional topics where brevity would read as coldness.

Confirm switching off in one line, then return to normal style.
