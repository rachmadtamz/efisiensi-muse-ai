# Changelog

## 0.2.0 — 2026-12-16

"100x / no artificial caps" edition. Selected core principles of each source, mixed, designed to avoid overlap:

- Removed hard caps: lean word budgets, focus 5-step cap, memory recall quota,
  80-word state summary, diff budget as a prohibition. Replaced with adaptive
  scaling — soft defaults only, content freely exceeds them.
- Router: depth modes quick / standard / deep / max ("mode max", "gas penuh",
  "100x"), auto-selected from complexity x stakes, user-forceable.
- muse-engineering (ECC side strengthened): primary-source research, parallel
  orchestration with subagents, adversarial reviewer track, before/after eval
  loop, continuous learning into memory.
- muse-memory (claude-mem side strengthened): capture observations during work,
  compact index at session start, layered recall without quotas.
- Guardrails kept and documented: no secrets/third-party personal data stored,
  risk warnings in full, verified-before-done, law and user instructions.
  Skill-level caps removed; platform/safety limits are not bypassed.

## 0.1.0 — 2026-12-16

First release. Six skills distilled for Muse from ECC, andrej-karpathy-skills,
caveman, claude-mem, and i-have-adhd (see ATTRIBUTION.md):

- `muse-essence` router with priority order, context budget, mode switches, evidence line
- `muse-core` thinking discipline with concrete thresholds (diff budget, abstraction rule)
- `muse-engineering` workflow with exact report format
- `muse-lean` token-lean output with word budgets and lite/full/ultra levels
- `muse-focus` action-shaped output with state line and 5-step cap
- `muse-memory` typed, dated observations and layered recall

Plus EXAMPLES.md, EVAL.md (evaluation plan), and EVAL-RESULTS.md (local simulation
and measured pack size). Not yet benchmarked on a fresh Muse install — see EVAL.md.
