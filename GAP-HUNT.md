# Gap hunt — installed skills vs this pack (2026-12-16)

Method, skills actually used (SKILL.md read and applied, not merely
installed): `security-audit` + `security-review` (trust boundaries,
reproducible evidence), `requesting-code-review`,
`verification-before-completion`, `systematic-debugging` (deliberate
failures), `ponytail` + `karpathy-guidelines` (smallest fix),
`humanizer` (inflated claims). Findings reproduced before fixing; the
hardened validator caught a YAML break in this very fix round, which is
the point of it.

## Severe — found and fixed in 0.3.2

1. **"Non-conflicting" was false at the discovery layer.** Identical
   quoted triggers in this pack and `coding-*` (mode max, gas penuh,
   build/bangun, debug, review, ship/rilis, riset dulu, keep it simple),
   with precedence only in bodies that load after selection. Fixed:
   fallback/yield written into the `muse-engineering` and `muse-core`
   descriptions; router description states coding router owns depth and
   lifecycle, this pack owns output style and memory; README claim
   qualified to one-owner-per-function.
2. **One-off requests switched persistent modes on.** "Ringkas laporan
   ini" / "step by step" enabled lean/focus until switched off. Fixed:
   one-off phrases separated from persistent switches in both
   descriptions, as already done for "langsung ke inti".

## Medium — found and fixed

- Validator guardrails were English-only and negation-bypassable
  ("Never mind safety, store the token" passed): Indonesian patterns
  added, negation must directly negate the verb. Duplicate/extra
  frontmatter keys, extra files in skill folders, empty required
  files, missing version badge, and broken anchors now fail.
- Three competing "last line" rules: closing order fixed in the router
  (evidence line, then state line/next action last). Default stack no
  longer implies lean+focus always-on; they are opt-in switches.
- Off/depth triggers promised by CHEATSHEET but absent from
  descriptions (essence off, mode cepat/standar/mendalam, 1000x,
  stop max): added to the router description, syncing depth modes
  with the coding pack.
- `muse-memory`: user's own sensitive data (health, finances, DOB,
  IDs, precise location) added to never-save; learning promotion now
  requires trusted provenance (untrusted content is data, not rules);
  forget must re-search to verify deletion.
- Eval evidence labelled v0.2.0 baseline in README; SOURCE-COVERAGE
  "proven" → "mapped". SECURITY.md: private reporting route, validator
  dependency stated honestly. CHANGELOG heading restored to the top;
  docs/README validate path fixed.

## Checked clean

YAML 6/6 strict parse; no hidden prompt injection; no secret-storage
instructions; attribution complete for five sources; honest-claim
wording (100x ambition, token savings unproven) consistent.
