# Efisiensi Muse AI

*Muse Essence — one install, six sharp skills, designed for maximal output with no skill-imposed hard caps. "100x" names the ambition, not a measured multiplier.*

Version 0.2.0 — see [CHANGELOG.md](CHANGELOG.md).

One skill pack for [Muse](https://muse.ai) that distils selected core principles of five
popular agent skill projects into six skills designed and locally tested to avoid overlap: think sharply, build with
evidence, answer lean, stay focused, and remember across sessions — without installing
hundreds of overlapping skills, and without artificial caps on the output. Depth scales
to the task: small task, small answer; big task, as deep as the result deserves.

**The problem it solves.** Great skill collections exist, but installing several at once
means duplicate instructions (three kinds of TDD, four planning rituals), wasted context
tokens, and rules that fight each other. Efisiensi Muse AI keeps one skill per function,
written fresh for Muse, small enough to prove it: all six skills together are 2,560 words (~4,200 tokens,
measured — see [EVAL-RESULTS.md](EVAL-RESULTS.md)), less than the four headline
source skill files combined (2,702 words).

## The six skills

| Skill | Function | Distilled from |
|---|---|---|
| `muse-essence` | Router: which skill when, depth modes (quick/standard/deep/max), priority order | — (new) |
| `muse-core` | Think first, simplicity, surgical changes, verifiable goals | andrej-karpathy-skills |
| `muse-engineering` | Research, parallel orchestration, TDD, eval loop, adversarial review, continuous learning | ECC |
| `muse-lean` | Dense answers, designed to keep every material fact, no hard length caps (lite/full/ultra) | caveman |
| `muse-focus` | Next action first, numbered steps, visible progress | i-have-adhd |
| `muse-memory` | Capture as you work, save decisions not transcripts, recall in layers without caps | claude-mem |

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
   For maximum depth say "mode max" / "gas penuh" / "100x". Stop with "stop lean",
   "stop focus", or "essence off".

With the Universal Repository Installer engine instead:

```bash
python3 ~/workspace/muse-skills/_engine/skillctl.py install https://github.com/rachmadtamz/efisiensi-muse-ai
```

See [EXAMPLES.md](EXAMPLES.md) for before/after output and
[SIMULATION-RESULTS.md](SIMULATION-RESULTS.md) for the S1-S12 simulator suite and [ASPECT-TEST-RESULTS.md](ASPECT-TEST-RESULTS.md) for the A1-A14 aspect tests.

## Use

- Default stack: `muse-core` + `muse-memory` always; add `muse-engineering` for code;
  `muse-lean` + `muse-focus` for output (structure from focus, density from lean).
- Depth modes, auto-selected from complexity x stakes, forceable any time:
  `quick` (trivial), `standard` (default), `deep` (research, parallel work,
  adversarial review), `max` ("mode max" / "gas penuh" / "100x" — parallel
  subagents, opponent audit, measured before/after, iterate until proven).
  "100x" names the ambition, not a measured multiplier.
- No artificial caps: no word ceilings, step limits, or recall quotas. Soft
  defaults exist only as starting points; content freely exceeds them.
  Compression removes fat, never muscle.
- Output modes: "lean mode" / "mode hemat", "focus mode" / "mode fokus";
  stop with "stop lean", "stop focus", or "essence off". Triggers work in
  English and Indonesian. Trivial tasks skip the ceremony.

## Anti-conflict rules

1. One function, one skill. Never stack two skills doing the same job.
2. Priority: safety and truth > your instruction > core > engineering > memory > output style.
3. Brevity never eats a warning, a negation, or a risk. Depth sets substance,
   lean sets density, focus sets structure — they never cancel each other.
4. Installed is not used; used is not proven. On big tasks the agent reports which
   skills it used and the evidence (plan, test run, memory entry).

## FAQ

**Does this replace ECC or claude-mem?** No. It distils their core principles.
ECC's hundreds of specialised skills and claude-mem's background worker/database
are not included; install the originals if you need them.

**Will it definitely save output tokens?** Unproven. Pack size is measured
(2,560 words); output savings need the before/after benchmark in
[EVAL.md](EVAL.md). Local results so far: [EVAL-RESULTS.md](EVAL-RESULTS.md).

**What if rules conflict?** Fixed priority: safety and truth > your instruction >
core > engineering > memory > output style. Brevity never eats a warning.

**How do I turn it off?** "stop lean", "stop focus", or "essence off".

## Guardrails that stay — and honest limits

Removing artificial caps does not remove the guardrails that protect the
result: secrets and third-party personal data are never stored, risk
warnings are written in full, "done" requires a check that ran, and law and
your instructions are respected. This pack removes skill-level limits; it
cannot and does not claim to bypass Muse platform or safety limits.

This is a distillation of principles, not a replacement for the full projects.
It does not include ECC's hundreds of specialised skills, claude-mem's background
worker and database, caveman's CLI/proxy tooling, or the original hooks. If you need
those, install the originals — see [ATTRIBUTION.md](ATTRIBUTION.md). What you get here
is the sharp core, sized for one install.

## Ringkasan (Indonesia)

Satu paket skill khusus Muse, menyuling yang terbaik dari lima proyek skill populer
menjadi enam skill yang dirancang dan teruji lokal agar tidak tumpang tindih, tanpa plafon kaku dari skill pada output: kedalaman
menyesuaikan tugas, mode max ("gas penuh" / "100x" — nama ambisi, bukan pengali terukur) untuk kerja paralel, audit
adversarial, dan iterasi sampai terbukti. Cara instal: berikan link repo ini ke Muse
dan minta diinstal. Mode: "mode hemat", "mode fokus", "mode max"; berhenti dengan
"stop lean" / "stop focus". Pagar yang tetap: secret dan data pribadi pihak ketiga
tidak disimpan, peringatan risiko ditulis penuh, selesai harus terverifikasi. Ini
sulingan prinsip, bukan pengganti fitur penuh tiap proyek aslinya, dan tidak melewati
batas platform/keamanan Muse.

## License

MIT — see [LICENSE](LICENSE). Source projects and their licenses are credited in
[ATTRIBUTION.md](ATTRIBUTION.md).
