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
