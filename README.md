# Efisiensi Muse AI

![Efisiensi Muse AI banner](assets/banner.svg)

![version](https://img.shields.io/badge/version-0.3.5-blue)
![skills](https://img.shields.io/badge/skills-6-green)
![license](https://img.shields.io/badge/license-MIT-lightgrey)
![for Muse](https://img.shields.io/badge/for-muse.ai-purple)

*Muse Essence — one install, six sharp skills, maximal output with no
skill-imposed hard caps. "100x" names the ambition, not a measured multiplier.*

Version 0.3.5 — see [CHANGELOG.md](CHANGELOG.md).

## 60 seconds

**What:** the thinking, output, and memory layer for
[Muse](https://muse.ai) — think before acting, build with
evidence, answer lean, stay focused, remember across sessions — as six
skills with one owner per function, distilled from five popular agent-skill projects
(ECC, andrej-karpathy-skills, caveman, claude-mem, i-have-adhd).
**For whom:** anyone who wants Muse sharper and denser without installing
hundreds of overlapping skills. **Difference:** one skill per function,
depth modes that scale instead of caps that shrink, fixed priority when
rules collide, evidence before "done".

**Install — copy this to Muse:**

> Install this skill pack: https://github.com/rachmadtamz/efisiensi-muse-ai
> Then verify all 6 skills are active: muse-essence, muse-core,
> muse-engineering, muse-lean, muse-focus, muse-memory.

> Instal paket skill ini: https://github.com/rachmadtamz/efisiensi-muse-ai
> Lalu verifikasi 6 skill aktif: muse-essence, muse-core,
> muse-engineering, muse-lean, muse-focus, muse-memory.

**After installing, say this (standard activation)** — installing only
puts the skills in place; this prompt verifies them and turns the modes
on, in that order:

> Activate this pack: run its validator and report the result as it is.
> Then turn on lean mode + focus mode and save them as my standing
> preference. Verify all 6 skills are active and list them. Pick depth
> automatically; use max only for large/risky work or when I say
> "mode max" / "gas penuh". Do not run any other script without my
> permission.

**Subset only (2 of the 4 packs) — installing just this pack and coding-muse-ai?**

> Activate both packs: run the efisiensi-muse-ai validator and the
> coding-muse-ai validator + eval, and report the results as they are.
> Then turn on lean mode + focus mode and save them as my standing
> preference. Verify all 6 efisiensi skills and 9 coding skills are
> active and list them. For coding, pick depth automatically: quick
> for small tasks, standard/deep for larger ones, max only for
> large/risky work or when I say "mode max" / "gas penuh". Do not run
> any other script without my permission.

Target platform: Meta's [Muse](https://muse.ai) personal agent.
A Muse Code install path (`muse skills install . --scope user` from a
clone) is documented by Meta but **unverified against this repo** — treat
it as untested, not as a supported install route.

**First try:** "Mode hemat + mode fokus", then give a task. For maximum
depth: "mode max" / "gas penuh" / "100x". ·
[Cheat sheet](CHEATSHEET.md) · [Walkthrough](WALKTHROUGH.md) ·
[FAQ](FAQ.md) · [Docs index](docs/README.md) ·
[Bahasa Indonesia](#bahasa-indonesia)

**The problem it solves.** Great skill collections exist, but installing
several at once means duplicate instructions (three kinds of TDD, four
planning rituals), wasted context tokens, and rules that fight each other.
Efisiensi Muse AI keeps one skill per function, written fresh for Muse:
all six skills together are 3,875 words (validator count) — far smaller as instructions
than installing the full source collections (measured — see
[EVAL-RESULTS.md](EVAL-RESULTS.md)). Depth scales to the task: small task,
small answer; big task, as deep as the result deserves.

## The four-pack family

One family, no overlap: pick by need, or install all four (33 skills).

| You need | Pack |
|---|---|
| Output style, focus, memory | [efisiensi-muse-ai](https://github.com/rachmadtamz/efisiensi-muse-ai) (this pack, 6 skills) |
| Building software | [coding-muse-ai](https://github.com/rachmadtamz/coding-muse-ai) (9 skills) |
| Any kind of video | [video-muse-ai](https://github.com/rachmadtamz/video-muse-ai) (9 skills) |
| Bug hunting / bug bounty | [bug-hunter-muse-ai](https://github.com/rachmadtamz/bug-hunter-muse-ai) (9 skills) |

**Install + activate all four — copy this to Muse:**

> Install and activate all four Muse skill packs: https://github.com/rachmadtamz/efisiensi-muse-ai https://github.com/rachmadtamz/coding-muse-ai https://github.com/rachmadtamz/video-muse-ai https://github.com/rachmadtamz/bug-hunter-muse-ai Run each pack's validator and eval where provided and report the results as they are. Turn on lean mode + focus mode and save them as my standing preference. Verify all 33 skills are active (6 efisiensi + 9 coding + 9 video + 9 hunter) and list them. Pick depth automatically; max only for large or high-value work or when I say "mode max" / "gas penuh". For bug hunting, always start from the scope gate. Do not offer choices and do not run any other script without my permission. Report each pack's version, validator/eval results, and the full skill list.

**Update this pack — copy this to Muse:**

> Update this pack to the latest version from https://github.com/rachmadtamz/efisiensi-muse-ai, run its validator/eval, and report the version before and after.

## The six skills

| Skill | Function | Distilled from |
|---|---|---|
| `muse-essence` | Router: which skill when, depth modes (quick/standard/deep/max), priority order | — (new) |
| `muse-core` | Think first, simplicity, surgical changes, verifiable goals | andrej-karpathy-skills |
| `muse-engineering` | Research, parallel orchestration, TDD, eval loop, adversarial review, continuous learning | ECC |
| `muse-lean` | Dense answers, every material fact kept, no length caps (lite/full/ultra) | caveman |
| `muse-focus` | Next action first, numbered steps, visible progress | i-have-adhd |
| `muse-memory` | Capture as you work, save decisions not transcripts, layered recall without caps | claude-mem |

Per-item proof of what essence is in, what was added, and what was
deliberately not taken: [SOURCE-COVERAGE.md](SOURCE-COVERAGE.md).

## Quickstart — say this, expect that

| You say | Mode/skill | Muse does |
|---|---|---|
| "Mode hemat + mode fokus" | lean + focus | Dense, action-shaped answers until switched off |
| "Ganti label tombol jadi Simpan." | quick | Changes it, verifies, one-line report |
| "Perbaiki bug login yang kadang gagal." | standard | Assumption stated, reproduce first, regression test, root-cause fix |
| "Mode max: audit performa API ini." | max | Parallel tracks, opponent audit, measured before/after |
| "Pikir dulu sebelum coding: …" | `muse-core` | Ambiguity and simplest path named before building |
| "Catat keputusan ini: …" | `muse-memory` | One typed, dated memory line: decision + reason |
| "Apa yang kita putuskan soal database?" | `muse-memory` | Layered recall, index first, no quota |
| "Ringkas laporan ini." | `muse-lean` | Answer first, every fact and risk kept |
| "Mode normal" | auto | Output modes off, depth back to auto |

Full trigger list: [CHEATSHEET.md](CHEATSHEET.md). One full session:
[WALKTHROUGH.md](WALKTHROUGH.md).

## Modes

- Depth, auto-selected from complexity × stakes, forceable any time:
  `quick` (trivial), `standard` (default), `deep` (research, parallel
  work, adversarial review), `max` ("mode max" / "gas penuh" / "100x" —
  parallel subagents, opponent audit, measured before/after, iterate until
  proven). "100x" names the ambition, not a measured multiplier.
- Output: "lean mode" / "mode hemat", "focus mode" / "mode fokus"; stop
  with "stop lean", "stop focus", "mode normal", or "essence off".
  Triggers work in English and Indonesian and persist across turns.
- No artificial caps: no word ceilings, step limits, or recall quotas.
  Soft defaults are starting points; content freely exceeds them.
  Compression removes fat, never muscle.
- Default stack: `muse-core` + `muse-memory` always; add
  `muse-engineering` for code; `muse-lean` + `muse-focus` for output.
  Trivial tasks skip the ceremony.

## Anti-conflict rules

1. One function, one skill. Never stack two skills doing the same job.
2. Priority: safety and truth > your instruction > core > engineering >
   memory > output style.
3. Brevity never eats a warning, a negation, or a risk. Depth sets
   substance, lean sets density, focus sets structure — they never cancel
   each other.
4. Installed is not used; used is not proven. On big tasks the agent
   reports which skills it used and the evidence (plan, test run, memory
   entry).

## With Coding Muse AI

Compatible by design with
[coding-muse-ai](https://github.com/rachmadtamz/coding-muse-ai): this pack
owns thinking discipline, output style, and memory; that pack owns the
coding lifecycle (brainstorm to incident). Install either or both;
neither duplicates the other.

## Included files

- `skills/` — the six skills above.
- `assets/banner.svg` — text banner shown at the top of this README.
- `scripts/validate-pack.py` — validates skill set, frontmatter, internal
  links, placeholders, version consistency, and hard-cap/secret guardrails.
  Run: `python3 scripts/validate-pack.py`
- [CHEATSHEET.md](CHEATSHEET.md) · [WALKTHROUGH.md](WALKTHROUGH.md) ·
  [EXAMPLES.md](EXAMPLES.md) · [FAQ.md](FAQ.md) ·
  [docs/README.md](docs/README.md) — user documentation.
- [SOURCE-COVERAGE.md](SOURCE-COVERAGE.md) ·
  [USER-AUDIT.md](USER-AUDIT.md) — coverage and user-side audits.
- [EVAL.md](EVAL.md) — evaluation plan; [EVAL-RESULTS.md](EVAL-RESULTS.md),
  [SIMULATION-RESULTS.md](SIMULATION-RESULTS.md),
  [ASPECT-TEST-RESULTS.md](ASPECT-TEST-RESULTS.md) — measured local results (v0.2.0 baseline; see GAP-HUNT.md).
- [RELEASE-v0.3.5.md](RELEASE-v0.3.5.md) — paste-ready release notes for v0.3.5.
- [RELEASE-v0.3.0.md](RELEASE-v0.3.0.md) — paste-ready release notes,
  repository description, topics, and CI workflow for the owner.
- [SECURITY.md](SECURITY.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ·
  [CONTRIBUTING.md](CONTRIBUTING.md) · [ATTRIBUTION.md](ATTRIBUTION.md)

## Guardrails that stay — and honest limits

Removing artificial caps does not remove the guardrails that protect the
result: secrets and third-party personal data are never stored, risk
warnings are written in full, "done" requires a check that ran, and law
and your instructions are respected. This pack removes skill-level limits;
it cannot and does not claim to bypass Muse platform or safety limits.

This is a distillation of principles, not a replacement for the full
projects. It does not include ECC's hundreds of specialised skills,
claude-mem's background worker and database, caveman's CLI/proxy tooling,
or the original hooks. Output-token savings in real use are unproven
until the before/after benchmark in [EVAL.md](EVAL.md) runs on real tasks;
pack size is the measured claim. If you need the full projects, install
the originals — see [ATTRIBUTION.md](ATTRIBUTION.md).

---

## Bahasa Indonesia

Efisiensi Muse AI adalah lapisan berpikir, output, dan memory untuk
[Muse](https://muse.ai): berpikir sebelum bertindak, membangun
dengan bukti, menjawab hemat, tetap fokus, dan mengingat lintas sesi.
Enam skill satu pemilik per fungsi, sulingan lima proyek skill populer: ECC,
andrej-karpathy-skills, caveman, claude-mem, dan i-have-adhd. Satu skill
pemilik tiap fungsi, mode kedalaman yang berskala, bukan plafon yang
menyusutkan.

**Instalasi satu langkah** — kirim ke Muse:

> Instal paket skill ini: https://github.com/rachmadtamz/efisiensi-muse-ai
> Lalu verifikasi 6 skill aktif: muse-essence, muse-core,
> muse-engineering, muse-lean, muse-focus, muse-memory.

**Setelah instalasi, katakan ini (aktivasi baku)** — instalasi hanya
memasang skill; prompt ini memverifikasi lalu menyalakan mode, urut:

> Aktifkan paket ini: jalankan validatornya dan laporkan hasilnya apa
> adanya. Setelah itu nyalakan mode hemat + mode fokus dan simpan
> sebagai preferensi tetap saya. Verifikasi 6 skill aktif, sebutkan
> daftarnya. Pakai kedalaman otomatis; mode max hanya untuk tugas
> besar/berisiko atau saat saya bilang "mode max" / "gas penuh".
> Jangan jalankan script lain tanpa izin saya.

**Subset saja (2 dari 4 paket) — instal paket ini dan coding-muse-ai saja?**

> Aktifkan kedua paket: jalankan validator efisiensi-muse-ai serta
> validator dan eval coding-muse-ai, laporkan hasilnya apa adanya.
> Setelah itu nyalakan mode hemat + mode fokus dan simpan sebagai
> preferensi tetap saya. Verifikasi 6 skill efisiensi dan 9 skill
> coding aktif, sebutkan daftarnya. Untuk coding pakai kedalaman
> otomatis: quick untuk tugas kecil, standard/deep untuk tugas besar,
> mode max hanya untuk tugas besar/berisiko atau saat saya bilang
> "mode max" / "gas penuh". Jangan jalankan script lain tanpa izin saya.

**Keluarga empat paket** — satu keluarga tanpa tumpang tindih; pilih sesuai
kebutuhan, atau instal keempatnya (33 skill):

| Butuh apa | Paket mana |
|---|---|
| Gaya output, fokus, memory | [efisiensi-muse-ai](https://github.com/rachmadtamz/efisiensi-muse-ai) (paket ini, 6 skill) |
| Bangun software | [coding-muse-ai](https://github.com/rachmadtamz/coding-muse-ai) (9 skill) |
| Semua jenis video | [video-muse-ai](https://github.com/rachmadtamz/video-muse-ai) (9 skill) |
| Berburu bug / bug bounty | [bug-hunter-muse-ai](https://github.com/rachmadtamz/bug-hunter-muse-ai) (9 skill) |

**Instal + aktifkan keempatnya — kirim ke Muse:**

> Instal dan aktifkan keempat paket skill Muse: https://github.com/rachmadtamz/efisiensi-muse-ai https://github.com/rachmadtamz/coding-muse-ai https://github.com/rachmadtamz/video-muse-ai https://github.com/rachmadtamz/bug-hunter-muse-ai Jalankan validator dan eval tiap paket bila tersedia, laporkan hasilnya apa adanya. Nyalakan mode hemat + mode fokus dan simpan sebagai preferensi tetap saya. Verifikasi 33 skill aktif (6 efisiensi + 9 coding + 9 video + 9 hunter) dan sebutkan daftarnya. Pakai kedalaman otomatis; mode max hanya untuk tugas besar/bernilai tinggi atau saat saya bilang "mode max" / "gas penuh". Untuk berburu bug, selalu mulai dari gerbang scope. Jangan beri pilihan dan jangan jalankan script lain tanpa izin saya. Laporkan versi tiap paket, hasil validator/eval, dan daftar lengkap skill.

**Perbarui paket ini — kirim ke Muse:**

> Perbarui paket ini ke versi terbaru dari https://github.com/rachmadtamz/efisiensi-muse-ai, jalankan validator/eval-nya, dan laporkan versi sebelum dan sesudah.

**Mode kedalaman** menyesuaikan besar tugas: `quick` untuk yang sepele,
`standard` bawaan, `deep` untuk yang kompleks/berisiko, dan `max`
("mode max", "gas penuh", "100x", "maksimalkan") untuk kedalaman penuh:
subagent paralel, audit lawan, ukur sebelum/sesudah, iterasi sampai
terbukti. "100x" adalah nama ambisi dan mode, bukan pengali terukur.

**Mode output:** "mode hemat" (padat, semua fakta dipertahankan) dan
"mode fokus" (aksi berikutnya di baris pertama, langkah bernomor, garis
status). Berhenti dengan "stop lean", "stop focus", "mode normal", atau
"matikan essence". Daftar pemicu lengkap ada di
[CHEATSHEET.md](CHEATSHEET.md), contoh satu sesi utuh di
[WALKTHROUGH.md](WALKTHROUGH.md), tanya jawab di [FAQ.md](FAQ.md).

**Coba pertama kali:** "Mode hemat + mode fokus", lalu beri tugas.
Untuk tugas besar: "Mode max: [tugas] sampai terbukti."

**Kompatibel dengan coding-muse-ai:** paket ini pemilik disiplin
berpikir, gaya output, dan memory; coding-muse-ai pemilik siklus coding.
Instal salah satu atau keduanya, tidak ada duplikasi fungsi.

**Jujur soal klaim:** ukuran paket terukur, penghematan token output di
pemakaian nyata belum terbukti sampai benchmark sebelum/sesudah berjalan
di tugas nyata. Pagar yang tetap: secret dan data pribadi pihak ketiga
tidak disimpan, peringatan risiko ditulis penuh, "selesai" wajib
terverifikasi. Paket ini tidak bisa dan tidak mengklaim bisa melewati
batas platform/keamanan Muse.

## License

MIT — see [LICENSE](LICENSE). Source projects and their licenses are
credited in [ATTRIBUTION.md](ATTRIBUTION.md).
