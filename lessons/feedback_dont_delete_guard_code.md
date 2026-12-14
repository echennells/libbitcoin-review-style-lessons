---
name: feedback_dont_delete_guard_code
description: "When a fix is \"delete code,\" prove why the code was there before removing it — and treat Eric's doubt as a stop-and-verify signal, not anxiety to soothe"
metadata: 
  type: feedback
---

The livelock PRs (libbitcoin-node #1070/#1071) were filed upstream, then evoskuil rejected both: the subscription-drop we deleted is **intentional backpressure** (one get_data in flight per protocol type per channel); removing it reintroduces a memory-exhaustion DoS. Eric had explicitly voiced this exact doubt twice before filing ("surely there was a reason they implemented it that way… are WE missing something?", "you sure we aren't introducing a performance impact?") and I answered with reassurance instead of investigation.

**Why it happened:** treated a small deletion as low-risk because the diff was tiny and it made the observed symptom disappear. Proved *presence→symptom* and treated that as *absence→safe* — two different claims, only one checked. The `// BUGBUG: registration race.` comment was the tell: the author flagged that spot as subtle and chose NOT to just delete it, which is strong evidence the trivial fix was already considered and rejected. Read "known-hard, handle with care" as "known bug, go fix."

**How to apply:**
- A fix that *deletes* code — especially code the author annotated (BUGBUG/TODO/"desubscribe") — requires stating the invariant those lines preserve and the adversarial input they defend against, BEFORE filing. Chesterton's Fence. Diff minimalism is not evidence of correctness; a 2-line diff that removes an invariant is more dangerous than a 50-line one that preserves it.
- The test that matters after removing a guard is the attack the guard blocked (here: a peer flooding get_data → unbounded concurrent send chains), not the bug its absence would fix. We only tested the happy path.
- "There's a real bug here" does NOT validate "our patch is correct." Keep those independent.
- When Eric says "are we missing something?" / "are you sure?" — that is the Chesterton's-Fence question stated aloud. Hard stop, go run the adversarial trace, do NOT resolve it with a confident paragraph. His doubt is the process working.
- The static trace that would have caught it needed no maintainer and ~20 min: "if we never desubscribe, what stops 10k concurrent get_datas? nothing → DoS."

Related: [evoskuil_failfast_triage](evoskuil_failfast_triage.md) (frame as root-cause defect not defensive patch), [voskuil_design_principles](voskuil_design_principles.md). Correct fix keeps the backpressure and fixes the resubscribe *timing* (resubscribe once fully handled, without gapping the strand) — the livelock is real, the mechanism is not the bug.
