# Changelog

## 0.3.5 — 2026-12-17
- Four-pack family section in README (EN + ID): need-to-pack table for
  efisiensi / coding / video / bug-hunter, identical install+activate
  prompt for all four packs (33 skills), old two-pack prompt relabelled
  as a subset. Update prompt added to README and FAQ (EN + ID).
  Text banner `assets/banner.svg` shown at the top of the README and
  registered in the validator inventory, together with
  RELEASE-v0.3.5.md. No skill behaviour or triggers changed.

## 0.3.4 — 2026-12-17
- Standard activation prompt added to README (EN + ID), CHEATSHEET, and
  FAQ, from a real two-Muse install report: post-install offers varied
  by agent (validator / modes / OFF in one, mode suggestion only in the
  other) and nothing was activated when the user picked none. One
  copy-paste prompt now fixes the order — validator first, then lean +
  focus as a standing preference, skills listed, max reserved for
  large/risky work, no other scripts without permission — plus an
  identical combined prompt for installing both packs, mirrored in
  coding-muse-ai. No skill behaviour changed.

## 0.3.3 — 2026-12-16
- Word-efficiency fix from blind benchmark (efficiency 20 vs 25):
  dense-evidence format in muse-lean (short evidence lines, each fact
  once, no phase repetition), report-density rule in router. No word
  caps; completeness and verification kept.

## 0.3.2 — 2026-12-16
- Gap hunt with installed skills (security-audit, security-review,
  requesting-code-review, verification-before-completion,
  systematic-debugging, ponytail, karpathy-guidelines, humanizer);
  see GAP-HUNT.md. Fixed: discovery-layer precedence vs coding-*
  written into descriptions, one-off phrases no longer switch
  persistent modes on, validator Indonesian guardrails + negation
  bypass + extra keys/files/anchors/badge, closing order, memory
  never-save user-sensitive data + trusted-provenance promotion +
  verified forget, depth-mode sync with coding pack.

## 0.3.1 — 2026-12-16
- External audit (Claude) reviewed claim by claim; see
  CLAUDE-AUDIT-REVIEW.md. Accepted: muse-engineering yields coding work
  to the coding-* pack when installed (fallback otherwise), trigger
  "langsung ke inti" moved from muse-core to muse-lean as a one-off,
  validator parses frontmatter as YAML, platform statement with Muse
  Code path labelled unverified.
## 0.3.0 — 2026-12-16

"Standar mentok" edition: source coverage proven per item, user side
completed, validator and CI added.

- SOURCE-COVERAGE.md: per-item audit of all five sources (ECC 328 skills
  grouped by function; caveman 22; claude-mem 35 concepts; karpathy and
  i-have-adhd item by item). Valuable gaps filled, written fresh:
  search-first adopt/extend/build, subagent return contracts, migration
  protocol, behaviour evals, destructive guard, trust-boundary hardening,
  context audit with honest savings attribution, loop safety, cost
  routing, persistent-artefact lean boundary, pre-send checks,
  group-and-rank lists, debug-spiral break, search-before-save memory
  with dedup, negative memory, recall query discipline, checkpoints.
- User side: README 60-seconds opening with install prompt EN+ID,
  quickstart table, full Bahasa Indonesia section, badges; new
  CHEATSHEET.md, WALKTHROUGH.md, FAQ.md (EN+ID), SECURITY.md,
  CODE_OF_CONDUCT.md, USER-AUDIT.md, docs/README.md index, issue and
  pull-request templates, dependabot for GitHub Actions.
- scripts/validate-pack.py (skill set, frontmatter, links, placeholders,
  version consistency, hard-cap/secret guardrails) with deliberate-failure
  tests; .github/workflows/validate.yml prepared (checkout@v7,
  setup-python@v7) for the owner to paste — see RELEASE-v0.3.0.md.
- Pack size re-measured after additions: 3,791 words (validator count) across six skills.
  "100x" remains the ambition/mode name, not a measured multiplier.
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
