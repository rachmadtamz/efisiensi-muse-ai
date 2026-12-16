# Efisiensi Muse AI

*Muse Essence — one install, six sharp skills.*

Version 0.1.0 — see [CHANGELOG.md](CHANGELOG.md).

One small skill pack for [Muse](https://muse.ai) that distils the essence of five
popular agent skill projects into six non-conflicting skills: think sharply, build with
evidence, answer lean, stay focused, and remember across sessions — without installing
hundreds of overlapping skills.

**The problem it solves.** Great skill collections exist, but installing several at once
means duplicate instructions (three kinds of TDD, four planning rituals), wasted context
tokens, and rules that fight each other. Efisiensi Muse AI keeps one skill per function,
written fresh for Muse, small enough to prove it: all six skills together are 1,859 words (~3,000 tokens,
measured — see [EVAL-RESULTS.md](EVAL-RESULTS.md)), less than the four headline
source skill files combined (2,702 words).

## The six skills

| Skill | Function | Distilled from |
|---|---|---|
| `muse-essence` | Router: which skill when, priority order, modes | — (new) |
| `muse-core` | Think first, simplicity, surgical changes, verifiable goals | andrej-karpathy-skills |
| `muse-engineering` | Research, plan, TDD, verification loop, self-review, security pass | ECC |
| `muse-lean` | Token-lean answers, every fact kept (lite/full/ultra) | caveman |
| `muse-focus` | Next action first, numbered steps, visible progress | i-have-adhd |
| `muse-memory` | Save decisions not transcripts, recall in layers | claude-mem |

## Install in Muse

Repository: https://github.com/rachmadtamz/efisiensi-muse-ai

1. Open [Muse](https://muse.ai) and send this ready-to-copy prompt:

   > Install this skill pack: https://github.com/rachmadtamz/efisiensi-muse-ai
   > Then verify all 6 skills are active: muse-essence, muse-core,
   > muse-engineering, muse-lean, muse-focus, muse-memory.

   Indonesian version:

   > Instal paket skill ini: https://github.com/rachmadtamz/efisiensi-muse-ai
   > Lalu verifikasi 6 skill aktif: muse-essence, muse-core,
   > muse-engineering, muse-lean, muse-focus, muse-memory.

2. Muse inspects the repo (6 skills, no scripts, no hooks, no security flags) and installs each skill.
3. Verify: ask "which muse-essence skills are installed?" — expect all six, active.
4. Try it: say "mode hemat + mode fokus" (or "lean mode + focus mode"), then give a task.
   Stop with "stop lean", "stop focus", or "essence off".

With the Universal Repository Installer engine instead:

```bash
python3 ~/workspace/muse-skills/_engine/skillctl.py install https://github.com/rachmadtamz/efisiensi-muse-ai
```

See [EXAMPLES.md](EXAMPLES.md) for before/after output and
[SIMULATION-RESULTS.md](SIMULATION-RESULTS.md) for the 10-simulator test suite.

## Use

- Default stack: `muse-core` + `muse-memory` always; add `muse-engineering` for code;
  `muse-lean` + `muse-focus` for output (structure from focus, economy from lean).
- Modes: "lean mode" / "mode hemat", "focus mode" / "mode fokus";
  stop with "stop lean", "stop focus", or "essence off". Triggers work in English and Indonesian.
- Trivial tasks skip the ceremony. Judgment beats ritual.

## Anti-conflict rules

1. One function, one skill. Never stack two skills doing the same job.
2. Priority: safety and truth > your instruction > core > engineering > memory > output style.
3. Brevity never eats a warning, a negation, or a risk.
4. Installed is not used; used is not proven. On big tasks the agent reports which
   skills it used and the evidence (plan, test run, memory entry).

## FAQ

**Does this replace ECC or claude-mem?** No. It distils their core principles.
ECC's hundreds of specialised skills and claude-mem's background worker/database
are not included; install the originals if you need them.

**Will it definitely save output tokens?** Unproven. Pack size is measured
(1,859 words); output savings need the before/after benchmark in
[EVAL.md](EVAL.md). Local results so far: [EVAL-RESULTS.md](EVAL-RESULTS.md).

**What if rules conflict?** Fixed priority: safety and truth > your instruction >
core > engineering > memory > output style. Brevity never eats a warning.

**How do I turn it off?** "stop lean", "stop focus", or "essence off".

## Honest limits

This is a distillation of principles, not a replacement for the full projects.
It does not include ECC's hundreds of specialised skills, claude-mem's background
worker and database, caveman's CLI/proxy tooling, or the original hooks. If you need
those, install the originals — see [ATTRIBUTION.md](ATTRIBUTION.md). What you get here
is the sharp core, sized for one install.

## Ringkasan (Indonesia)

Satu paket skill kecil khusus Muse, menyuling intisari lima proyek skill populer
menjadi enam skill yang tidak bertabrakan: berpikir tajam, membangun dengan bukti,
menjawab hemat token, tetap fokus, dan mengingat antar sesi. Cara instal: berikan
link repo ini ke Muse dan minta diinstal. Mode: "mode hemat", "mode fokus",
berhenti dengan "stop lean" / "stop focus". Ini sulingan prinsip, bukan pengganti
fitur penuh tiap proyek aslinya.

## License

MIT — see [LICENSE](LICENSE). Source projects and their licenses are credited in
[ATTRIBUTION.md](ATTRIBUTION.md).
