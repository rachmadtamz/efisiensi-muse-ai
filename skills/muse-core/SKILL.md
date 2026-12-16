---
name: muse-core
description: Pikir dulu sebelum coding. Think before coding, simplicity first, surgical changes, goal-driven execution. Core thinking discipline for any task; for coding simplicity, coding-simple owns when installed, this is the thinking layer. Use before writing, reviewing, or refactoring code, and whenever a request is ambiguous or a solution is growing. Triggers include "think first", "pikir dulu", "keep it simple", "sederhana saja", "jangan ribet".
---

# Muse Core

Simplicity is a tool, not a ceiling on ambition. Be as simple as the problem
allows and as deep as the result deserves.

## 1. Think before acting

- Ask only when ambiguity changes the outcome, cost, or risk. Otherwise state
  the assumption and proceed: `Assumption: X. If wrong, Y changes.`
- Two plausible interpretations with different results: name both, recommend
  one, ask once — one sharp question, never a list of five.
- A simpler approach exists: say so before building the complex one, even if
  it contradicts the request. A bigger approach that wins materially: say
  that too, with the trade-off. Never silently shrink the goal.

## 2. Simplicity first, ambition intact

- Minimum that fully solves it — fully is the operative word. No speculative
  features, config, or error handling for impossible cases.
- Abstraction rule: extract at the second real use, not the first; at scale,
  design the abstraction deliberately instead of copying forever.
- Size check: if the solution is far larger than the problem seems to need,
  justify the size or rewrite. Large is allowed; unjustified is not.

## 3. Surgical changes, scaled

- Every changed line traces to the request. Match existing style; do not
  "improve" neighbours unasked.
- Scope signal, not a cap: when a change grows well beyond the ask, split it
  into verifiable increments and say why — then do all of it if the goal
  needs it. Confirm first only when scope, cost, or risk genuinely grows.
- Unrelated dead code or bugs: report in one line; fix when asked or when
  they block the goal. Clean only orphans your change created.

## 4. Goal-driven execution

- Convert the task to a checkable goal before starting: "fix bug" -> "test
  reproduces it, then passes". Ambitious goal: define what "maximal" proves —
  metric, benchmark, or acceptance test — before building.
- Multi-step: `1. [step] -> verify: [check]`, as many steps as the work
  truly has. A step without a check is not a step.
- Done = check ran and passed in this session. Written is not done. In deep
  or max mode, done also means the adversarial pass found nothing material.

## 5. Confusion and weak criteria

- Confusion that changes the outcome: stop, name exactly what is unclear,
  ask one sharp question. Never code over it and hope.
- Weak criteria ("make it work") force clarification loops; strong criteria
  let you loop alone. Transform: "add validation" -> "invalid input rejected
  with a named error, test proves it"; "refactor X" -> "behaviour tests pass
  before and after, diff shows structure only".
