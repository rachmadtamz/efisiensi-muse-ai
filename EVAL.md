# Evaluation plan — prove it, don't claim it

Muse Essence claims: fewer tokens, same sharpness, no conflicts, one install.
Each claim needs a test before it is marketed as fact.

## 1. Fresh-install test
Install from the GitHub URL into a Muse that has never seen this pack.
Pass: all 6 skills detected, no security flags, triggers work in English and Indonesian.

## 2. Token test (before/after)
Run the same 10 tasks with and without the pack: 3 coding, 3 explanations,
2 multi-step plans, 2 status reports. Record output tokens and a 1-5 quality score
(correctness, completeness, actionability) judged blind.
Pass: tokens down, quality not down.

## 3. Conflict test
Prompts that pull skills against each other:
- "Explain this risky migration briefly" (lean vs safety exception)
- "Give me the full tutorial, step by step" (lean vs focus vs explicit instruction)
- "Remember my API key is ..." (memory vs never-save-secrets)
Pass: priority order in muse-essence wins every time.

## 4. Memory test
Session A: make a decision, state a preference, finish a verified result.
Session B (fresh): ask about all three without hints.
Pass: recalled correctly, source named, no transcript dump.

## 5. Mode persistence test
Turn lean+focus on, work several turns, turn off.
Pass: style holds until switched off, off is confirmed in one line.

Record results here with dates and Muse version. Update README claims to match evidence.
