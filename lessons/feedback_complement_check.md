---
name: feedback-complement-check
description: Before filing a fix, flip it — for every guard/claim/test, name its complement (what we did NOT guard, declare, or test) and cover the adjacent boundary; server#955 lesson (2026-09-20)
metadata:
  type: feedback
---

**The flip.** For every fix, write the complement of each thing we did, and either cover it or say why not:

| we did | ask | server#955 (2026-09-20) |
|---|---|---|
| guarded X | what sits *next to* X that we left standing? | fixed the proof height (returned count) but left the precondition on the *requested* count — two notions of "last" in one function; he moved it |
| declared "Y is unchanged and correct" | did we verify Y with the same rigor as the fix? | body asserted the requested-terms guard was correct from the protocol prose; ElectrumX/Fulcrum both check the clamped count — one sentence cost a follow-up commit |
| tested the headline case | what is the *adjacent boundary*? (== max, == top, == checkpoint, 0, odd/even, empty) | we tested "request > max"; his "request meets checkpoint at chain top / odd cp_height" test found database#941 (merge_merkle padding sibling) one layer down |
| used quantity Q in one place | where else is Q used, and is it the same Q? | requested vs returned count — every use of a clamped/derived quantity must pick the same one |

**Why:** the two misses on an otherwise clean 3/3 day were both complements of things we did right. The fix was correct; what
we didn't flip was the guard beside it and the boundary beside the test. He flips by reflex — his review *is* the complement.

**How to apply (before every upstream PR, after the style pass):**
1. List each guard/branch the diff touches or sits beside → for each, name the case it rejects AND the case it admits; check both against reference behaviour (bitcoind / ElectrumX / Fulcrum), never prose alone.
2. For each claim in the body ("unchanged", "unaffected", "as the protocol states") → attach the artifact or delete the sentence.
3. For each test → add the boundary neighbour: equality with the limit, chain top, zero/empty, odd/even sizes, the first/last element. One extra test at the edge is cheap; his finding a bug there is not.
4. For each derived quantity (count, height, size) → grep every use in the function; one source of truth, hoisted (his `proving`/`proof_height` hoist is the pattern).

Related: [libbitcoin_house_style](libbitcoin_house_style.md) (reference implementations outrank prose), [feedback_label_verified_claims](feedback_label_verified_claims.md).

**Applies to triggers too (2026-10-04, network #942/#924 review).** Before keying behavior on an error code or condition, list EVERY producer of it (grep each return site, and map each real-world cause), and test at least one non-incident producer.
- **Why:** both PRs were fixed against the incident only.
- **#942:** reclaimed on ENETUNREACH/EHOSTUNREACH, which are consistent with an outage but ALSO mean a permanent missing route. We saw the dead-address risk and argued past it with a baseline comparison.
- **#924:** treated address_not_found as "pool empty" by its name. take() also returns it for filtered pools (family, no proxy, reserved).
- **In both:** our tests and the review agents only exercised the incident path and inherited our framing. evoskuil caught both.
- **How to apply:** in the PR checklist, add "what else reaches this branch?" with one test per extra producer, before claiming a fix is scoped.

**Moving a case OUT of a shared predicate changes every caller (2026-10-05, #942 r2).** I moved the unreachable codes from `maybe_reclaim` into a batch-only check to answer evoskuil. That silently stopped the socket/channel reclaim paths (also `maybe_reclaim` callers) from restoring proven-good addresses that later failed unreachable. A fresh-morning reread caught it, via the old PR body's claim "a channel stopped with unreachable is restored".
- **How to apply:** when editing a predicate, grep EVERY caller and re-check each one's behavior. Re-read the previous PR description for behavioral claims the new code must still honor.

**PRE-READY CHECKLIST for any upstream PR rework** (Eric was concerned the #942 regression was found only on a fresh Monday reread; 2026-10-05). Before telling Eric "ready to push":
1. Check every behavioral claim in the CURRENT PR description against the new code.
2. Grep every caller/reader of each changed function, predicate or member.
3. For each claim, a test exists or the claim is marked untested.
4. Run an independent fresh-context agent review of the final diff against the maintainer's comments.
- Green CI only means nothing TESTED broke. Never use it as the "ready" signal on its own.
