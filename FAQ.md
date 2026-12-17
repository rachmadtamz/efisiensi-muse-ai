# FAQ & Troubleshooting

## What is this, in one sentence?
Six Muse skills — think sharply, build with evidence, answer lean, stay
focused, remember across sessions — distilled from five popular agent-skill
projects, with depth modes instead of caps.

## How do I install it?
Send Muse the install prompt in [README.md](README.md) or
[CHEATSHEET.md](CHEATSHEET.md). Muse inspects the repo, installs the six
skills, and verifies they are active. No account, token, or payment needed;
the repo is public. Then send the standard activation prompt from
[README.md](README.md) ("After installing, say this"): it runs the
validator first, then turns lean + focus on as a standing preference.
Installed is not activated — without that prompt the modes stay off.

## Install failed or skills are not active. What now?
1. Check the URL is exactly `https://github.com/rachmadtamz/efisiensi-muse-ai`.
2. Ask Muse: "verify which muse-* skills are active and reinstall any missing".
3. If your Muse uses a skill registry, ask it to validate the registry and
   report the count before/after.
4. Still stuck: open an issue with Muse's exact error message.

## A mode or skill did not trigger. Why?
Triggers are words plus context. Use an exact phrase from
[CHEATSHEET.md](CHEATSHEET.md) ("mode hemat", "mode fokus", "mode max",
"pikir dulu") or name the skill ("pakai muse-lean untuk laporan ini").
Modes persist across turns until switched off; "mode normal" resets output
modes and depth to auto, "matikan essence" turns the whole pack off.

## Does it conflict with coding-muse-ai or other packs?
It is designed not to. This pack owns thinking discipline, output style,
and memory; [coding-muse-ai](https://github.com/rachmadtamz/coding-muse-ai)
owns the coding lifecycle. Install either or both. If you also run the full
source packs (ECC's hundreds of skills, caveman, claude-mem, …), expect
overlap — this pack alone is the distilled set, one skill per function.

## Does it replace ECC or claude-mem?
No. It distils their core principles. ECC's specialised skills and
claude-mem's background worker/database are not included; install the
originals if you need them. See [SOURCE-COVERAGE.md](SOURCE-COVERAGE.md)
for exactly what essence is in and what was deliberately not taken.

## Will it definitely save output tokens?
Unproven in the wild. Pack size is measured (see
[EVAL-RESULTS.md](EVAL-RESULTS.md)); output savings need the before/after
benchmark in [EVAL.md](EVAL.md) on real tasks. "100x" names the ambition
and the max mode, not a measured multiplier.

## How do I update?
Send Muse this prompt; it reinstalls from the same URL (new versions
replace the old skills), runs the validator/eval, and reports the version
before and after. Check [CHANGELOG.md](CHANGELOG.md) for what changed.
Your memory and project files are untouched by an update.

> Update this pack to the latest version from https://github.com/rachmadtamz/efisiensi-muse-ai, run its validator/eval, and report the version before and after.

## How do I uninstall?
Say "matikan essence" to switch it off, or ask Muse to remove the six
`muse-*` skills and validate the registry. Nothing else was installed: no
binaries, hooks, daemons, telemetry, or accounts.

## Is my data stored anywhere?
Only what you ask Muse to remember, under the memory rules in
`muse-memory`: decisions and preferences, typed and dated. Secrets,
credentials, and other people's personal data are never stored. See
[SECURITY.md](SECURITY.md).

---

## Bahasa Indonesia

**Ini apa?** Enam skill Muse — berpikir tajam, membangun dengan bukti,
menjawab hemat, tetap fokus, mengingat lintas sesi — sulingan lima proyek
skill populer, dengan mode kedalaman, bukan plafon.

**Instal bagaimana?** Kirim prompt instal di [README.md](README.md) ke
Muse; Muse memeriksa repo, menginstal enam skill, dan memverifikasi
semuanya aktif. Tanpa akun, token, atau pembayaran.

**Instal gagal / skill tidak aktif?** Cek URL persis
`https://github.com/rachmadtamz/efisiensi-muse-ai`, lalu minta Muse
memverifikasi skill `muse-*` yang aktif dan menginstal ulang yang kurang.
Masih gagal: buka issue dengan pesan error persisnya.

**Mode tidak terpicu?** Pakai frasa persis dari
[CHEATSHEET.md](CHEATSHEET.md): "mode hemat", "mode fokus", "mode max",
"pikir dulu". Mode bertahan antar giliran sampai dimatikan; "mode normal"
mengatur ulang, "matikan essence" mematikan seluruh paket.

**Bentrok dengan coding-muse-ai?** Tidak, dirancang kompatibel: paket ini
pemilik disiplin berpikir, gaya output, dan memory; coding-muse-ai pemilik
siklus coding. Instal salah satu atau keduanya.

**Pasti hemat token?** Belum terbukti di pemakaian nyata. Ukuran paket
terukur; penghematan output butuh benchmark sebelum/sesudah di tugas nyata.
"100x" nama ambisi dan mode max, bukan pengali terukur.

**Update bagaimana?** Kirim prompt ini ke Muse; Muse menginstal ulang
dari URL yang sama, menjalankan validator/eval, dan melaporkan versi
sebelum dan sesudah:

> Perbarui paket ini ke versi terbaru dari https://github.com/rachmadtamz/efisiensi-muse-ai, jalankan validator/eval-nya, dan laporkan versi sebelum dan sesudah.

**Uninstall?**
"matikan essence", atau minta Muse menghapus enam skill `muse-*`.
Tidak ada binary, hook, daemon, telemetri, atau akun yang ikut terinstal.
