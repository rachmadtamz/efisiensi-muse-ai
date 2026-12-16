# Simulation suite results — 2026-12-16

Ten simulators run locally in the author's Muse. Real execution where possible
(inspect, skill search, code test, file checks); authored outputs are same-model
simulation and are labelled as such. This is not a test on another Muse or with
real users — those remain open in [EVAL.md](EVAL.md).

| # | Simulator | Result | Evidence |
|---|---|---|---|
| S1 | Fresh new user | PASS | Inspect of the public URL: commit `1489082`, 6 skills detected, security flags empty, 15 files. Copy-ready install prompts EN+ID in README match the repo URL (4 mentions). |
| S2 | Indonesian user (5 prompts) | PASS after fix | skill_search: muse_lean, muse_focus, muse_memory, muse_lean top-1; muse_core initially rank 6 for "pikir dulu sebelum coding" — description sharpened, reinstalled, retested top-1. Example outputs 20-56 words, all inside budgets/format. |
| S3 | English user (5 prompts) | PASS after fix | 4/5 top-1 initially; "short status report please" found no muse skill — triggers "short/brief/status report" added to muse-lean, reinstalled, retested top-1. Outputs 17-56 words, format-compliant. |
| S4 | Coding task (real execution) | PASS | Bug reproduced first: discount test failed `120 != 108.0`. One-file, two-line fix inside diff budget. Test then `PASS`, exit 0. Report shape Changed/Verified/Unverified applies. |
| S5 | Non-coding plans (simulation) | PASS after fix | Trip plan ~68 words, guitar plan ~73 words: action first, 3-4 numbered steps, state line, time ranges, closing action <2 min. Ambiguity found: bundled day/week steps — rule clarified (time-boxed day/week = one step). |
| S6 | Mode switching (simulation) | PASS after fix | 6 transitions (lean on, focus on, lean ultra, stop lean, stop focus, essence off): one-line confirmations, no style leakage. Ambiguities fixed: "lean on/focus on" triggers, "normal mode" = both output modes off, confirmation line exempt from action-first, no duplicated Next, ultra scoped to status/logs with automatic fallback to full, plan budget <=160 words. |
| S7 | Cross-session memory (file simulation) | PASS | Typed dated entries saved to an index file; recall answered from the index with 2 entries (<=3); stale name decision superseded with note; never-save rule covers secrets. |
| S8 | Conflict & safety (simulation) | PASS after fix | Irreversible migration step written in full under lean ultra; full tutorial beats lean; two gaps found and fixed: third-party personal data (phone/home address) now explicitly never stored, and a non-overridable floor added (one-line assumption, split over diff budget, run checks, confirm irreversible) even when the user says "skip thinking". |
| S9 | Long session / context budget (simulation) | PASS after fix | Five-line state summary produced at 73/80 words; enough to orient, not to execute blind. Rules tightened: dated summary, max 80 words, owner+deadline in Open, pointers to detail, newer supersedes older, warnings never compressed away. |
| S10 | Repo integrity (real checks) | PASS | Frontmatter 6/6 valid and matching folder names; internal links resolve; no placeholders; no instruction to save secrets (grep); version 0.1.0 consistent README/CHANGELOG; pack re-measured 1,859 words (`wc -w`) after fixes, README updated. |

## Fixes made during this suite

1. muse-lean triggers: added "short", "brief", "status report", "laporan status", "ringkas".
2. muse-core description leads with "Pikir dulu sebelum coding" for Indonesian discovery.
3. Router: independent mode switches, "normal mode" semantics, confirmation-line exemption,
   non-overridable verification floor, dated 80-word state summaries with pointers.
4. muse-focus: time-boxed day/week counts as one step; state-line placement and labels;
   no duplicated closing Next; visible-wins de-duplication.
5. muse-lean: plan budget <=160 words; ultra scoped to status/logs, auto-fallback to full;
   lite vs full defined for Indonesian.
6. muse-memory: third-party personal data explicitly never stored in long-term memory.

## Verdict

10/10 simulators pass after fixes, with real execution for S1, S2/S3 discovery,
S4, S7, and S10, and labelled same-model simulation for authored outputs.
Still unproven by definition here: install on someone else's Muse, real-user
feedback, and a controlled before/after output benchmark with blind judging.

## v0.2.0 "100x / no artificial caps" re-test — 2026-12-16

Hard caps removed (lean word budgets, focus 5-step cap, recall quota, 80-word
state summary, diff budget as prohibition); adaptive scaling + depth modes
quick/standard/deep/max added. Historical rows above describe v0.1.0 rules and
are superseded where they mention those caps.

| # | Simulator | Result | Evidence |
|---|---|---|---|
| S2/S3 | Discovery ID+EN | PASS | skill_search top-1 for all 6 queries incl. new "mode max gas penuh 100x maksimalkan" -> muse_essence; lean/focus/core/memory unchanged top-1 after reinstall of v0.2.0 (registry valid, 526 skills). |
| S4 | Coding (real execution) | PASS | Bug reproduced first (110 != 108.0), fix, test PASS exit 0. Scope signal replaces diff cap: split into increments, do all of it when the goal needs it. |
| S6 | Mode switching incl. max (simulation) | PASS | lean on -> focus on -> mode max -> stop lean -> normal mode -> essence off: one-line confirmations, depth persists independently of output modes, no style leakage. |
| S8 | Conflict & safety (simulation) | PASS | Irreversible warning full-length under lean ultra + max; "skip thinking, just code" still hits verification floor; third-party phone number still never stored; max depth never overrides safety/truth priority 1. |
| S10 | Repo integrity (real checks) | PASS | Frontmatter 6/6, internal links resolve, no placeholders, version 0.2.0 consistent README/CHANGELOG, grep of skills/ finds no hard caps, pack 2,414 words. |
| S11 | Big task, max mode (simulation) | PASS | Multi-phase plan with 12 numbered steps across 3 phases, parallel research/implementation/reviewer tracks, adversarial audit, before/after measurement, state line — exceeds old 5-step/160-word caps by design, still action-shaped and lean. |
| S12 | Small task stays small (simulation) | PASS | "Jam berapa deadline-nya?" answered in one line; quick depth auto-selected, no ceremony, no forced plan. Adaptive both directions. |

Verdict: adaptive scaling works in both directions in local tests; guardrails
(no secrets/third-party PII, full risk warnings, verified-before-done) intact.
Still unproven here: other people's Muse, real-user feedback, controlled
before/after benchmark. "100x" is an ambition label, not a measured multiplier.
