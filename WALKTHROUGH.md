# Walkthrough — one session, end to end

A complete example you can imitate. The user speaks Indonesian and keeps
requests short on purpose — the pack supplies the depth and the structure.

## 1. Switch the output modes on

> "Mode hemat + mode fokus."

Muse confirms in one line (`muse-essence` router), then every answer is
lean (`muse-lean`: answer first, no ceremony) and action-shaped
(`muse-focus`: next action first, numbered steps, state line). The modes
persist until "stop lean" / "stop focus" / "mode normal".

## 2. A real task, standard depth

> "Perbaiki bug login yang kadang gagal."

- `muse-core` first: assumption stated ("intermittent = race or expiry,
  not credentials"), simplest path named before building anything.
- `muse-memory` before asking: checks prior decisions about auth instead
  of making the user repeat themselves.
- `muse-engineering`: reproduce before fixing, failing test kept as a
  regression test, smallest change to green, root cause fixed, real checks
  run, diff re-read as a hostile reviewer.
- Report, lean and focused:

  ```
  Fixed: token refresh race — two parallel refreshes invalidated each other.
  Verified: regression test red before, green after; full suite passes.
  Unverified: production traffic pattern.
  Done: reproduce + fix + tests | Now: — | Next: watch error rate 24h
  ```

## 3. A big task, max depth

> "Mode max: audit dan maksimalkan performa API ini."

Depth `max` (`muse-essence`): the work decomposes into parallel tracks
(research, implementation, adversarial review), performance is measured
before and after, and iteration continues while a material improvement is
reachable. "100x" names the ambition, not a measured multiplier — the
report carries the measured numbers, whatever they are.

## 4. Memory across sessions

> "Catat: kita pilih Postgres, bukan Mongo, karena transaksi."

`muse-memory` saves one typed, dated line — decision plus reason, not a
transcript. Next session, "apa yang kita putuskan soal database?" recalls
it in layers: index first, detail on demand, no recall quota. "Lupakan
itu" deletes it including copies that would resurrect it.

## 5. What never gets compressed

A destructive step, a security warning, or an irreversible confirmation is
written in full sentences even in lean ultra. Brevity never eats a warning,
a negation, or a risk — that priority is fixed in the router.

## What you copy

- Say the goal; add "mode max" when stakes are high, "sederhana saja" when small.
- Switch output once ("mode hemat + mode fokus"); it persists.
- Expect assumptions stated, checks run, and an evidence line on big tasks:
  `Skills used: core, engineering (deep). Evidence: plan + test run.`
