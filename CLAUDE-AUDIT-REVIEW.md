# External audit review (Claude) — 2026-12-16

An external audit by Claude proposed fixes to this pack (based exactly
on v0.3.0). Each claim was verified before applying; accepted items
land as 0.3.1.

| # | Claim | Verdict | Evidence / decision |
|---|---|---|---|
| 1 | Validator should reject invalid YAML frontmatter | **True in direction, accepted adapted** | No skill here was invalid (all 6 parse with a real YAML parser), but the class of bug was real — it had bitten `coding-plan` in the sister pack. Validator now parses frontmatter as YAML (PyYAML when available, targeted heuristic otherwise) with precise error wording. |
| 2 | `muse-engineering` competes with `coding-*`; it should yield | **True, accepted adapted** | FAQ/README already gave coding to Coding Muse AI, yet `muse-engineering` was a full coding workflow with no precedence rule. It now states it is the coding fallback when `coding-*` is absent; explicit user request and non-coding research/audit remain its territory. Router table and default stack synchronised. |
| 3 | Trigger "langsung ke inti" belongs to `muse-lean`, not `muse-core` | **True, accepted with caveat** | Semantically output density, matching lean's "to the point". Moved in both descriptions and the cheat sheet. Caveat handled: the phrase alone is a one-off request for that answer; lean persists only when switched on. |
| 4 | Target platform statement + Muse Code install line | **Partly accepted** | Platform statement accepted. The Muse Code command is **unverified against this repo** and labelled untested in README, not a supported route. |
| 5 | Version 0.3.1 + word count | **Accepted, recomputed** | Version bumped; word count recomputed by the validator after edits, not copied. |

Verdict: no bug was live in this pack, but the audit closed a real
precedence contradiction, put a trigger in its right home, and hardened
the validator against a bug class that had already bitten the sister
pack.
