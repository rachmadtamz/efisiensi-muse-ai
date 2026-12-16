# Source coverage — per-item audit (v0.3.0, 2026-12-16)

Method: each source was inventoried from its locally installed copy, item
by item, and mapped to this pack: **ADA** (present), **SEBAGIAN** (partial),
**TIDAK** (absent). Valuable gaps found by the audit were added in v0.3.0,
written fresh; the tables below show the state after those additions.
Deliberately-not-taken items carry their reason. This is a distillation of
principles, not a clone: specialised and platform-specific machinery stays
in the originals.

## affaan-m/ECC — 328 skills, grouped by function

Each of the 328 skills was assigned one primary category by function
(328 assigned, 0 missing, 0 double-counted). Only 116 (35%) are general;
190 (58%) are narrow specialisation. ECC's own stated essence —
plan → test → implement → review → verify → remember → improve, optimise
context and persist everything else — is covered by `muse-core` +
`muse-engineering` + `muse-memory` + the router.

| Category | Count | Status | Where / representative |
|---|---:|---|---|
| Stack-specific (language/framework) | 79 | TIDAK, deliberate | `django-*`, `react-*`, `kotlin-*` — same patterns/testing/security quintet repeated per stack; coding detail belongs to coding-muse-ai |
| Core engineering & research | 41 | SEBAGIAN → essence ADA | `muse-core`, `muse-engineering` §1–2, 5, 7 (search-first adopt/extend/build added v0.3.0) |
| Agent harness / orchestration / loops | 36 | SEBAGIAN | Router depth + delegation; loop safety, subagent contracts, iterative retrieval added v0.3.0 |
| Narrow vertical domains | 33 | TIDAK, deliberate | `healthcare-*`, `defi-*`, `scientific-*` — regulated/narrow, fast-staling |
| Design / content / media / marketing | 30 | TIDAK, deliberate | `muse-lean`/`muse-focus` shape output only |
| Infra / DevOps / DB / homelab | 26 | TIDAK, deliberate | Generic verify/rollback only; Muse has its own connectors |
| Business / ops / product | 22 | TIDAK, deliberate | Goal-checking in `muse-core` covers the transferable part |
| Meta-ECC / skill-system / config | 22 | SEBAGIAN | Router shortlist + evidence line; skill stocktake and context audit added v0.3.0. Platform config mechanisms not taken |
| Context / memory / learning / cost | 16 | SEBAGIAN → essence ADA | `muse-memory`, router context economy, deterministic-first and cost routing added v0.3.0 |
| Testing / QA / verification / eval | 15 | SEBAGIAN | `muse-engineering` §3–4; behaviour evals with baseline added v0.3.0 |
| Security / compliance, general | 8 | SEBAGIAN | `muse-engineering` §5, 7: destructive guard, fact-forcing gate, trust-boundary hardening added v0.3.0 |

## multica-ai/andrej-karpathy-skills — 1 skill, 19 items → `muse-core`

Coverage ≈ 95% after v0.3.0. ADA: explicit assumptions, multiple
interpretations shown not silently picked, push back with the simpler way
(and the bigger way when it wins materially), minimum code, no speculative
features/config/error handling, abstraction at second real use, surgical
changes, every changed line traces to the request, orphan cleanup,
goal-driven execution, step → verify plans without step caps.
SEBAGIAN by design: "caution over speed" is rebalanced by depth modes
(quick for trivial work); the 200→50-line rewrite test became a size check
without numeric caps; dead code is reported and fixed when it blocks the
goal. Added v0.3.0: stop-and-name-the-confusion rule, weak-vs-strong
criteria diagnostic with validation/refactor transforms.

## JuliusBrussee/caveman — 22 skills → `muse-lean` + pack

| Group | Skills | Status |
|---|---|---|
| Voice | `caveman`, `ultracave`, `megacave` | ADA for caveman/ultracave essence (answer first, kill ceremony, payload verbatim, negations kept, lite/full/ultra); `megacave` (Classical Chinese) TIDAK — wrong language for this pack's users, small noisy saving by its own admission |
| Artefact formats | `caveman-commit`, `caveman-review` | Added v0.3.0 to `muse-engineering` §7: why-over-what commits, one-line severity review findings |
| Context economy | `caveman-compress`, `caveman-explore`, `cavecrew`, `caveman-stats`, `caveman-help` | SEBAGIAN → essence ADA in v0.3.0: context audit + safe instruction-file compression, subagent return contracts, absence-claim verification, measured-only savings claims, mode-status query without switching |
| Engineering mini-skills | `investigate-first`, `lean-build`, `migration`, `safe-refactor`, `surgical-patch`, `verify-and-stop` | SEBAGIAN → essence ADA in v0.3.0 (`muse-engineering` §7, `muse-core` §3): falsification-ranked hypotheses, expand→migrate→verify→contract, pass/fail/unavailable/blocked taxonomy, stop without polishing |
| Caveman Cloud product | `caveman-setup`, `caveman-discover`, `caveman-evidence-review`, `caveman-optimize`, `caveman-manage`, `caveman-learn` | TIDAK as product (gateway/MCP/dashboard machinery); transferable discipline distilled in v0.3.0: measured/inferred/verified evidence buckets, paired before/after evaluation, fail-closed on unknown state, token-sink audit with honest attribution |

Also added v0.3.0 to `muse-lean`: persistent-artefact boundary (lean is
for chat; code/commits/docs/memory written in full), compress style not
language, pre-send check, diff display rules, ultra technique detail.

## thedotmack/claude-mem — 35 concepts → `muse-memory` + router

Audit before v0.3.0: ADA 4, SEBAGIAN 17, TIDAK 14 — most TIDAK being
platform infrastructure. After v0.3.0 additions, the discipline layer is
covered; the machinery is deliberately not.

ADA (essence): capture at the moment, not end-of-session reconstruction;
typed, dated entries; layered recall index → timeline → detail with
relevance deciding depth and no quota; forget including resurrecting
copies; volatile facts re-verified; search-before-save with dedup/merge;
negative memory (gotchas, trade-offs, failed approaches); entry quality
(searchable title, exact non-secret identifiers, verified/reported/
inferred status, source, project scope); recall query discipline (scoped
first, empty ≠ never happened, later-correction check, batch fetch);
summary-is-not-evidence with raw-source pointers; private markers binding
paraphrases, typed placeholders instead of secret values; milestone
checkpoints with tried-and-failed and ruled-out paths; learning promotion
from recurring lessons to rules.
TIDAK, deliberate: hook-based automatic capture, worker/SQLite/vector/MCP
infrastructure, viewer UI, cloud sync and team brains, auto-generated
folder context files, knowledge-agent corpora, read-every-file codebase
learning (conflicts with relevance-driven reading), scheduled digests.
Muse's native memory replaces the machinery; this pack supplies the
discipline. One claude-mem behaviour is explicitly not copied: explicit
save storing private content verbatim — here, never-save wins.

## ayghri/i-have-adhd — 1 skill, ~20 items → `muse-focus`

ADA: next action first, numbered steps, state line across turns, tangent
suppression, specific time estimates, visible wins, persistence with
one-line switch confirmation, full explanation on request, destructive
confirmation, one clarifying question on real ambiguity.
Added v0.3.0: group-and-rank for long lists (instead of a five-item cap),
matter-of-fact error tone, debug-spiral break, win plus self-verification
command, first-line/last-line pre-send check.
TIDAK, deliberate: the five-item list cap and fewest-steps rule (artificial
caps this pack exists to remove — grouping and sequencing replace them),
the ADHD rationale text itself (the derived rules are kept), and the
always-on hook mechanism (cross-session persistence here is a saved user
preference, stated honestly in the router).

## Verdict

The essence of all five sources is in the pack, now proven per item rather
than claimed. What remains partial is procedural depth of the largest
frameworks, deliberately compressed into one skill per function; what is
absent is specialised domain content and other platforms' machinery, by
design and recorded above.
