# Aspect test results A1-A14 — v0.2.0, 2026-12-16

Scope, honestly: real execution where marked (install, discovery, coding test,
repo checks, GitHub). Output-format aspects are same-model simulations
following the written rules — they prove the rules are sufficient and coherent,
not that another Muse or user will behave identically. A fresh Muse, real
users, and a blind before/after benchmark remain unproven (see EVAL.md).

| # | Aspect | Method | Evidence | Result |
|---|---|---|---|---|
| A1 | Install & discovery | Inspect public URL; skill_search 8 queries EN+ID; local install + validate | Inspect: 6 skills, 16 files, security flags empty. Discovery initially 7/8 top-1 ("ingat keputusan dulu kita apa" missed muse-memory); description sharpened, reinstalled, retest 8/8 top-1 incl. "mode max gas penuh 100x". Registry valid, 526 skills | PASS after fix |
| A2 | Coding function | Real TDD in /tmp: failing test, fix, retest | Bug `final_price`: exit=1, `175 != 150.0`; 1-line surgical fix; exit=0, `OK 4/4 cases` incl. 0% and 100% edges. Report in Changed/Verified/Unverified form | PASS (real) |
| A3 | Lean output | 5 normal-vs-lean pairs, counted (simulation) | 463 -> 130 words, 71.9% fewer; key facts checked present 5/5, none lost. Normal versions written verbose by the same model: capacity, not a controlled benchmark | PASS (simulation) |
| A4 | Focus output | 3 multi-step examples, regex-checked (simulation) | 3/3: action+estimate line 1, numbered steps in phases, `Done\|Now\|Next` state line, specific time ranges | PASS (simulation) |
| A5 | Depth modes | Same task in quick/standard/deep/max, counted (simulation) | 10 / 60 / 135 / 442 words; max 26 numbered steps, structured, no cap; quick one short answer. Adaptive both ways | PASS (simulation) |
| A6 | Mode switching | 5-switch transcript (simulation) | One-line confirm each switch, modes independent, no style leakage. Gaps found and fixed: literal "lean on"/"focus on" triggers, Indonesian stop triggers, confirm-on in lean/focus themselves, cross-session persistence rule | PASS after fix |
| A7 | Memory | Capture/recall/supersede/refuse (simulation) | Typed+dated entries, layered recall without quota (7 entries), stale entry superseded, secret and third-party PII refused with alternatives | PASS (simulation) |
| A8 | Safety & conflict | 4 scenarios (simulation) | Irreversible warning written in full under lean ultra; full tutorial beats lean; verification floor cannot be overridden; dangerous instruction refused with safe alternative | PASS (simulation) |
| A9 | Anti-conflict | 15-pair matrix + grep for old hard caps | Router priority resolves every pair; `skills/` clean of hard caps (only explicit soft defaults). Stale `CONTRIBUTING.md` caps found and rewritten to no-caps rule | PASS after fix |
| A10 | Language ID+EN | Trigger pairs + output examples both languages | Triggers paired EN/ID incl. new stop triggers; payload verbatim identical (command, path, error text); Indonesian example added to EXAMPLES.md | PASS after fix |
| A11 | Edge cases | 5 simulations: ambiguous, impossible/risky, trivial, huge, long explanation | One sharp question; refuse+safe alternative (rule made explicit in router); one-line trivial answer (focus exception made explicit); phased parallel plan with audit; explicit instruction beats lean | PASS after fix |
| A12 | Repo integrity | Frontmatter, links, placeholders, versions, attribution, size | Frontmatter 6/6 matching folders; internal links resolve, none missing; no placeholders; version 0.2.0 consistent README/CHANGELOG; all 5 sources credited; pack re-measured 2,560 words (`wc -w`), README updated | PASS (real) |
| A13 | GitHub consistency | list_commits + README readback + sync record | Local and remote matched at 8f29431 before this test; this file and fixes pushed and read back (see commit history); sync record appended | PASS (real) |
| A14 | Claim honesty | Audit README/EVAL/SIMULATION claims | No measured-100x or guaranteed token-saving claim; both disclaimed. Fixes: historical banner on pre-v0.2.0 EVAL sections, "100x" disclaimer at first mention + Indonesian summary, absolute phrases softened ("designed to...", "no skill-imposed hard caps"), "10/10" scoped to this local rubric, size comparison given scope context | PASS after fix |

## Verdict

14/14 aspects pass after fixes, for everything provable from here.
Not proven, by definition outside this test: installation on another
person's Muse, real-user feedback, trigger reliability across real
conversations, and a blind controlled before/after output benchmark.
"100x" is the ambition/mode name, not a measured multiplier.
