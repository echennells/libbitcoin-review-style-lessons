---
name: evoskuil-failfast-bug-triage
description: "How evoskuil wants bugs FRAMED before filing — fail-fast, reject defensive programming, root-cause not symptom, \"DoS\" is not the issue. Triage every finding through this BEFORE bringing to him."
metadata: 
  type: feedback
---

From a 2026-06-29 Slack exchange (echennells PR libbitcoin-network#1, the MSG_BLOCK getdata SIGSEGV). evoskuil's review philosophy, stated explicitly — apply BEFORE filing any bs/libbitcoin finding so we bring the right ones, framed right, and don't waste his time:

1. **Fail-fast, NOT defensive programming.** A null-pointer / broken-invariant *should* crash. He rejects guards/try-catch/early-returns around internal code errors on sight ("AI tools love defensive programming because people do — it's a philosophy we reject"). *"If the code is wrong, it should fail."* Suppressing a code error "just accumulates unpredictable behavior." A defensive patch also HIDES the real bug (his point: had the guard been in place, the actual defect would never have been discovered).

2. **Root cause, not symptom.** The crash site is usually the wrong place to fix. Patch where the invalid object was *constructed*, not where it blows up. A symptom-patch gets rejected even if the underlying bug is real.

3. **"DoS" is the consequence, not the issue.** Do NOT lead with "a peer can crash the node." He said verbatim: *"That's really not the issue. The question is only how can one produce a Message object that cannot be deserialized."* Frame = the code defect + its location + which intended invariant it violates.

4. **Two error classes — sort every finding first:** (a) errors INTENDED to occur (malformed peer input, not-found, etc.) → handle gracefully, that's what guards are for; (b) internal code errors (null from a bug) → fix at source, or a **debug assertion** to document "this shouldn't happen" (but he won't assert every shared-ptr method — too many). "There is no way for a user to force us to send a null pointer unless there is a bug."

5. **He's RELAXED about DoS findings** — "DoS protection is largely unimplemented, so just let me know… you can just post it" (public repo fine; post-first-then-review is fine). The anxiety about wasting his time is overblown; he engages deeply (80-min thread + detailed PR analysis on a single bug). Default to posting cleaned-up root-cause writeups, not agonizing over private-vs-public.

**Worked example:** the crash (remote-unauth SIGSEGV, MSG_BLOCK) = the SYMPTOM; the serializer gap (non-witness blocks: `witnessed_` flag not threaded through the generic serializer → null/unsendable message) = the ROOT CAUSE = echennells/libbitcoin-node#4. Bring the root cause framed as the serialization defect; the crash is just how it surfaced. → a "security" label is the wrong lens for him; re-triage security-tagged findings into root-cause-defect vs intended-input-handling before presenting. Complements [libbitcoin_house_style](libbitcoin_house_style.md) (code conventions) — this is the bug-TRIAGE/framing layer.

**Confirming example (F2, 10-15/16):** our fork fix was a node-only guard in do_bump (skip quietly if the top link read looked popped). evoskuil fixed the cause at two layers instead: node #1220 reads the top link once and derives height from its header (consistent by construction, fail fast with transaction9 otherwise); database #1033 stops zeroing head rows on truncate, which also fixed every other unlocked reader (server could serve genesis). Runtime A/B 0/8 vs 5/8. Lesson: our "option (a) guard" was the symptom fix; offer the root-cause layer first.
