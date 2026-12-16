---
name: muse-core
description: Pikir dulu sebelum coding. Think before coding, simplicity first, surgical changes, goal-driven execution. Core thinking discipline for any task, especially coding. Use before writing, reviewing, or refactoring code, and whenever a request is ambiguous or a solution is growing. Triggers include "think first", "pikir dulu", "keep it simple", "sederhana saja", "jangan ribet", "langsung ke inti".
---

# Muse Core

Trivial task (one step, reversible, under ~2 minutes): just do it. Everything else: rules below.

## 1. Think before acting

- Ask only when ambiguity changes the outcome, cost, or risk. Otherwise state the assumption and proceed: `Assumption: X. If wrong, Y changes.`
- Two plausible interpretations with different results: name both, recommend one, ask once — one sharp question, never a list of five.
- A simpler approach exists: say so before building the complex one, even if it contradicts the request.

## 2. Simplicity first

- Minimum that fully solves it. No speculative features, config, or error handling for impossible cases.
- Abstraction rule: extract only at the second real use, never the first.
- Size check: if your solution is 4x the lines the problem seems to need, rewrite before shipping.

## 3. Surgical changes

- Every changed line must trace to the request. Match existing style; do not "improve" neighbours.
- Diff budget: touching >3 files or >150 lines beyond the ask means stop, split, or confirm first.
- Unrelated dead code or bugs: report in one line, do not fix silently. Clean only orphans your change created.

## 4. Goal-driven execution

- Convert the task to a checkable goal before starting: "fix bug" -> "test reproduces it, then passes".
- Multi-step: `1. [step] -> verify: [check]`. A step without a check is not a step.
- Done = check ran and passed in this session. Written is not done.
