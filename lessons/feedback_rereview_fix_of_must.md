---
name: feedback-rereview-fix-of-must
description: "after a reviewer MUST-fix, re-review the rewrite itself AND runtime-test the exact attack shape the reviewer described before calling it done"
metadata:
  type: feedback
---

When a review finds a MUST (e.g. the first must-fix item on a review memo), the fix for it is new code that needs its own review pass
and a test aimed at the *reviewer's exact setup*, not a nearby shape. 10-20: I rewrote the memo (ancestry closure) after
ToB round 2, ran suites + a DoS harness that used a straight-line chain (the linear case even the broken version passes),
and reported "DoS fine". Eric: "this is a big oversight buddy!"

**Why:** a harness that the pre-fix code also passes proves nothing about the fix; a rewrite triggered by a MUST is the
code most likely to carry a new defect.

**How to apply:**
- Before reporting a MUST as fixed, run the flip on the test: the pre-fix build must FAIL it (same rule as [feedback_complement_check](feedback_complement_check.md)).
- Copy the reviewer's setup literally into the harness (shape, sizes, both triggers they named, e.g. readers AND admission).
- Queue a review round on the rewrite diff alone; say "unreviewed" until it lands ([feedback_label_verified_claims](feedback_label_verified_claims.md)).
