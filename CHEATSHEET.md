# Cheat Sheet — Efisiensi Muse AI

One page. Every trigger and mode. English and Indonesian work.

## Install (copy, paste to Muse)

> Install this skill pack: https://github.com/rachmadtamz/efisiensi-muse-ai
> Then verify all 6 skills are active: muse-essence, muse-core,
> muse-engineering, muse-lean, muse-focus, muse-memory.

> Instal paket skill ini: https://github.com/rachmadtamz/efisiensi-muse-ai
> Lalu verifikasi 6 skill aktif: muse-essence, muse-core,
> muse-engineering, muse-lean, muse-focus, muse-memory.

## Activate (copy, paste to Muse after installing)

> Activate this pack: run its validator and report the result as it is.
> Then turn on lean mode + focus mode and save them as my standing
> preference. Verify all 6 skills are active and list them. Pick depth
> automatically; use max only for large/risky work or when I say
> "mode max" / "gas penuh". Do not run any other script without my
> permission.

Both packs installed? Use the combined activation prompt in
[README.md](README.md) instead — same text in both repos.

## Depth modes — substance scales, never capped

| Say | Mode | What happens |
|---|---|---|
| (nothing) | auto | Depth picked from complexity × stakes × reversibility |
| "quick mode", "mode cepat" | quick | Act directly, minimal ceremony, verify |
| "standard mode", "mode standar" | standard | Brief plan, execute, verify |
| "deep mode", "mode mendalam" | deep | Primary-source research, parallel parts, adversarial review |
| "mode max", "gas penuh", "100x", "maksimalkan" | max | Parallel subagents, opponent audit, measured before/after, iterate until proven |
| "normal mode", "mode normal" | auto | Output modes off, depth back to auto |

"100x" names the ambition, not a measured multiplier.

## Output modes

| Say | Skill | Effect |
|---|---|---|
| "lean mode", "mode hemat", "be brief", "singkat saja", "hemat token" | `muse-lean` | Answer first, fluff gone, every fact kept |
| "lean lite / full / ultra" | `muse-lean` | Density level; deep substance returns to full |
| "focus mode", "mode fokus", "step by step", "langkah demi langkah" | `muse-focus` | Next action first, numbered steps, state line |
| "stop lean", "berhenti hemat" | — | Lean off |
| "stop focus", "berhenti fokus" | — | Focus off |
| "essence off", "matikan essence" | — | Whole pack off |

Modes persist across turns until switched off. Confirm each switch in one line.

## Skill → trigger words

| Need | Skill | Say (EN / ID) |
|---|---|---|
| Which skill, depth, priority | `muse-essence` | "essence mode", "pakai essence", "mode max", "gas penuh" |
| Think first, simplicity, scope | `muse-core` | "think first", "pikir dulu", "keep it simple", "jangan ribet" |
| Build, fix, review, ship, research | `muse-engineering` | "build", "fix", "audit", "bangun", "perbaiki", "cek error", "riset dulu" |
| Dense wording, facts kept | `muse-lean` | "lean mode", "mode hemat", "ringkas", "laporan status" |
| Action-shaped output | `muse-focus` | "focus mode", "mode fokus", "satu-satu saja" |
| Remember / recall / forget | `muse-memory` | "remember", "ingat", "catat", "apa yang kita putuskan", "lupakan" |

## First commands to try

1. "Mode hemat + mode fokus" → lean, action-shaped answers from now on.
2. "Mode max: [big task] sampai terbukti." → full depth, parallel, audited.
3. "Pikir dulu sebelum coding: [task]." → assumptions and simplest path first.
4. "Catat keputusan ini: [decision + reason]." → typed, dated memory entry.
5. "Apa yang kita putuskan soal [topic]?" → layered recall, no quota.

## Rules that never bend

- Safety and truth > your instruction > core > engineering > memory > style.
- Brevity never eats a warning, a negation, or a risk.
- Secrets and other people's personal data are never stored.
- "Done" requires a check that ran in this session.
- Installed is not used; used is not proven — big tasks report evidence.
