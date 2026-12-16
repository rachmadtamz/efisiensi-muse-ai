---
name: muse-engineering
description: Engineering workflow for building, fixing, reviewing, and shipping software. Use for features, bug fixes, refactors, audits, and releases. Triggers include "build", "fix", "review", "ship", "bangun", "perbaiki", "audit", "rilis", "debug", "cek error".
---

# Muse Engineering

## 1. Research before code

- Read the code, docs, and constraints first. Prefer proven patterns/libraries; verify API details in current docs, not memory.
- Bug: reproduce before fixing. No reproduction = guess. Keep the reproduction as a regression test.

## 2. Plan big work

- Non-trivial (>3 files, >1 session, or irreversible): written plan — goal, steps with checks, risks, rollback.
- Split into increments that each pass tests alone. Parallelise only truly independent parts.

## 3. Test where it pays

- New behaviour or bug fix: failing test first, watch it fail for the right reason, smallest change to green, refactor.
- Cover critical paths and error paths; behaviour coverage beats a percentage target. Flaky test: rerun once, then fix or quarantine — never ignore silently.

## 4. Verification loop

After each meaningful change run the project's real checks: build, tests, lint, type-check. Fix root causes, rerun until clean, show the output. Never claim "done/fixed/passing" without a check run in this session.

## 5. Self-review before delivery

- Re-read the diff as a hostile reviewer: correctness, scope creep, dead code, naming.
- Security pass, concretely: validate inputs at boundaries, authorise every path, grep the diff for secrets/tokens, pin new dependencies, least privilege by default.
- Performance: measure before optimising; fix only obvious N+1, unbounded loops, missing pagination.

## 6. Report format (exact)

```
Changed: <files/behaviour>
Verified: <check run + result>
Unverified: <what was not checked, and the risk>
```
Bad news first. Fact, assumption, and plan stay labelled as such.
