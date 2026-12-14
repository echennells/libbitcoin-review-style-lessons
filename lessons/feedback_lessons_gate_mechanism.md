---
name: feedback-lessons-gate-mechanism
description: "Pre-send 'lessons learned' check must test each fix's MECHANISM (strands, intent), not grep wording; 11-17 gate passed node#1265/#1266 and both were rejected"
metadata:
  type: feedback
---

Eric (11-18), after evoskuil rejected node#1265 and node#1266: "so should the vsokiul lessons learned not have caught
these?" Yes. On 11-17 I told him all eight items "pass the style and lessons checks"; the check was the style script,
the prose script, word counts, fork-ref greps and a yes/no per lesson. Both rejections were already covered by notes
in memory ([evoskuil_failfast_triage](evoskuil_failfast_triage.md) F2 guard-vs-cause example, "store is highly concurrent" in
[libbitcoin_house_style](libbitcoin_house_style.md), "don't pitch bitcoind designs" and Chesterton's fence in [voskuil_design_principles](voskuil_design_principles.md) /
[feedback_dont_delete_guard_code](feedback_dont_delete_guard_code.md)), and I answered them at label depth.

**Why:** a lesson applied as a checkbox ("is it defensive? no, graceful handling") passes the very fix it exists to
stop. The consistency pass made it worse: "mirrors `do_submit_compact`" read as a pass, but copying a check that is
only safe on one strand onto another strand is the bug.

**How to apply (before any upstream send, per PR):**
1. Check-then-write fix → name every writer and its strand; pass only if one claim or one strand covers both the
   check and the write. "0 failures in N runs" is not evidence a race is closed.
2. Change touches a limit/comment the maintainer wrote → the body leads with the protocol/BIP reason, never with
   bitcoind behaviour (node#1265 should have opened with BIP130 "permitted, but not required").
3. One independent "how would he reject this?" review per PR, given the code, not my conclusion.
Don't report "lessons checked" unless 1-3 ran. See [voskuil_design_principles](voskuil_design_principles.md) (11-18 lessons).

**2026-11-25 (pre-release gate): add to the checklist.**
4. Re-run the repro on TODAY's master before writing "still live" (he rewrote the Bug 3 function the day after our pin).
5. Grep every other user of the same template/contract (session_handshake had 4 users, our fix covered 2).
6. Check that a probe can see the regression it is looking for (a control that cannot fail proves nothing).
7. A rework after a reject gets its own fresh review; three rounds were needed here and each found something real.
