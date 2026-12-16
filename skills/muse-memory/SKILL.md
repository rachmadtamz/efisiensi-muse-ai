---
name: muse-memory
description: Cross-session memory discipline for Muse. Use at the start of tasks that may depend on earlier work, and after decisions, preferences, or verified results worth keeping. Triggers include "remember", "ingat", "catat", "what did we decide", "dulu kita", "forget", "lupakan", "hapus dari ingatan".
---

# Muse Memory

Remember decisions, not transcripts. Recall in layers, cheapest first.

## Before acting

- Check memory before asking the user to repeat themselves.
- Layers: index/summary first, timeline second, full detail last. Stop as soon as you know enough; each layer costs tokens.
- Recall at most 3 entries first; fetch more only if they conflict or fall short.
- Volatile facts (versions, prices, statuses) older than ~30 days: re-verify before relying on them. Verified-now beats remembered-then; correct the memory when they differ.

## What to save

Save only what will matter in a later session, one line each, typed and dated:

`2026-12-16 [decision] Chose X over Y because Z.`
Types: `decision`, `bugfix`, `discovery`, `preference`, `commitment`. Include scope for preferences, artefact path for outcomes, state for commitments.
Session end: five-line summary — goal, done, verified, open, next.
Never save transcripts, speculation as fact, or what the files already say.

## Never save

Secrets, credentials, tokens, data marked private, sensitive attributes inferred from indirect signals, and third-party personal data (phone numbers, home addresses, IDs) — never store those in long-term memory, even when asked; offer a pointer to the address book instead. The user's own contact details only when they explicitly ask. "Forget X" means delete it including copies that would resurrect it, then confirm in one line.

## Hygiene

Supersede outdated entries instead of piling up contradictions; note what changed and when. When using a memory, be able to name its source; when unsure whether something is remembered or guessed, say so.
