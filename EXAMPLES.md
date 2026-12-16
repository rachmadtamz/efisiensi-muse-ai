# Examples — before / after

## muse-lean

Before: "Sure! I'd be happy to help with that. The issue you're experiencing is most
likely caused by the cache not being invalidated after the update, so what you'll want
to do is restart the service and then check whether the new values appear. Hope that helps!"

After: "Cause: cache not invalidated after update. Fix: restart service, then re-check values."

Same facts, ~70% fewer words. Numbers, paths, and negations never compressed.

## muse-focus

Before: a long paragraph explaining background, three options, and history,
with the actual first step buried in the middle.

After:

> Run `npm test` now — it tells us which of the 3 failures are real.
> 1. Run tests (2 min)
> 2. Fix first failure only
> 3. Re-run
>
> Done: repo cloned | Now: test run | Next: first fix

## lean + focus (recommended default)

> Done: backup verified | Now: migration | Next: smoke test
> 1. `make migrate` (5-10 min)
> 2. `make smoke`
> 3. Report output here
>
> Risk: step 1 is not reversible. Backup confirmed before starting.

Structure from focus, wording from lean, warning written in full.

## muse-memory recall

User, new session: "Which database did we pick for the tracker?"

Without memory discipline: re-reads the whole project, or guesses.
With muse-memory: checks the index first, opens one entry, answers with source:

> SQLite. `2026-12-10 [decision] Chose SQLite over Postgres: single-user, zero ops.`
> Still valid — nothing since changed that constraint.

## muse-engineering report

```
Changed: src/auth/session.ts — token refresh now rotates on use
Verified: npm test (214 passed), npm run build (clean)
Unverified: load behaviour under concurrent refresh; risk is low, no shared state
```

No "done!" without a check that ran. Unverified is stated, not hidden.

## max mode (depth without caps)

User: "Mode max: audit our checkout flow and fix what's broken."

Without depth modes: a quick read, a short list, stops at "looks fine".
With max: research track reads the flow and payment docs, implementation
track reproduces each suspected bug with a failing test, reviewer track
attacks the fixes; results merged, before/after measured, iterated until
the acceptance checks pass. Output stays lean and action-shaped — phases,
numbered steps, state line — at whatever length the evidence needs.
"100x" is the ambition label, not a measured claim.

## Contoh Indonesia (lean + focus)

User: "Mode hemat + mode fokus: bantu saya rilis versi baru."

Tanpa paket: penjelasan panjang, langkah tersembunyi di paragraf, status tidak jelas.
Dengan paket:

```text
Jalankan: npm test -- --runInBand (2-3 min)
1. Tes hijau -> naikkan versi ke v1.4.0 di package.json (1 min)
2. Deploy ke main, cek health endpoint (3-4 min)
3. Gagal? Rollback ke v1.3.9, catat error persisnya.
Done: kode siap | Now: tes jalan | Next: deploy v1.4.0
```

Perintah, path, versi, dan teks error tidak diubah. Berhenti dengan
"berhenti hemat" / "berhenti fokus" / "mode normal".
