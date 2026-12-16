# Release v0.3.0 — paste-ready notes

The GitHub App used by Muse cannot create releases, edit repository
description/topics, or push workflow files, so the repository owner
pastes these once in the web UI. Everything below is ready to copy.

## 1. CI workflow (new file `.github/workflows/validate.yml`)

Create the file at
https://github.com/rachmadtamz/efisiensi-muse-ai/new/main
with name `.github/workflows/validate.yml` and this content, then commit:

```yaml
name: validate-pack
on:
  push:
  pull_request:
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: "3.x"
      - name: Validate pack structure
        run: python3 scripts/validate-pack.py
```

After that, every push and pull request validates the pack automatically,
and dependabot keeps the Actions versions current monthly.

## 2. Repository description (About gear icon)

Six non-conflicting Muse skills: think sharply, build with evidence,
answer lean, stay focused, remember across sessions. Depth modes instead
of caps. EN + Bahasa Indonesia.

## 3. Topics (About -> Topics, type each then Enter)

muse, ai-skills, ai-agent, developer-tools, indonesia, token-efficiency,
memory, productivity

## 4. Release (Releases -> Draft a new release, tag v0.3.0)

Title: Efisiensi Muse AI v0.3.0 — source coverage proven, user-audited

### English

One install, six skills for Muse, no artificial caps. "100x" names the
ambition and the max mode, not a measured multiplier.

- Per-item source coverage audit (SOURCE-COVERAGE.md): ECC's 328 skills
  grouped by function, caveman's 22, claude-mem's 35 concepts, karpathy
  and i-have-adhd item by item — essence in, gaps filled, deliberate
  exclusions recorded with reasons.
- Sharper skills: search-first reuse decisions, subagent return
  contracts, migration protocol, behaviour evals, destructive guard,
  context audit with honest savings attribution, loop safety, cost
  routing, lean persistent-artefact boundary, pre-send checks,
  search-before-save memory with dedup and negative memory.
- User side completed: 60-seconds README with install prompt EN+ID,
  quickstart, cheat sheet, walkthrough, FAQ EN+ID, security policy,
  code of conduct, docs index, issue/PR templates.
- Validator script + CI workflow (paste-ready), dependabot for Actions.
- Compatible with coding-muse-ai: this pack owns thinking, output, and
  memory; that pack owns the coding lifecycle.

Install: tell Muse "Install this skill pack:
https://github.com/rachmadtamz/efisiensi-muse-ai then verify all 6 skills
are active."

### Bahasa Indonesia

Satu instalasi, enam skill untuk Muse, tanpa batas buatan. "100x"
adalah nama ambisi dan mode max, bukan pengali terukur.

- Audit cakupan sumber per item (SOURCE-COVERAGE.md): 328 skill ECC
  dikelompokkan per fungsi, 22 skill caveman, 35 konsep claude-mem,
  karpathy dan i-have-adhd per item — intisari masuk, gap dilengkapi,
  yang sengaja tidak diambil tercatat alasannya.
- Skill lebih tajam: keputusan reuse search-first, kontrak return
  subagent, protokol migrasi, eval perilaku, guard destruktif, audit
  konteks dengan atribusi penghematan yang jujur, keamanan loop, routing
  biaya, batas artefak persisten untuk mode hemat, pre-send check,
  memory search-before-save dengan dedup dan memori negatif.
- Sisi pengguna tuntas: README 60 detik dengan prompt instal EN+ID,
  quickstart, cheat sheet, walkthrough, FAQ EN+ID, kebijakan keamanan,
  code of conduct, indeks docs, template issue/PR.
- Skrip validator + workflow CI (siap tempel), dependabot untuk Actions.
- Kompatibel dengan coding-muse-ai: paket ini pemilik berpikir, output,
  dan memory; paket itu pemilik siklus coding.

Instal: katakan ke Muse "Instal paket skill ini:
https://github.com/rachmadtamz/efisiensi-muse-ai lalu verifikasi 6 skill
aktif."
