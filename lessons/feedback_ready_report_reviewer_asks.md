---
name: feedback-ready-report-reviewer-asks
description: "Before calling a PR \"ready to push\", check it against every reviewer request in the reviewer's own words, and lead the report with what's UNVERIFIED or not yet run"
metadata:
  type: feedback
---

12-09, sv2-apps PR 1043 round 1: I told Eric the fork commit was ready for the upstream push "whenever you give the OK".

What I missed:
- GitGab19 had asked for two things. The commit did only one.
- I had inherited the research's "ask him: here or follow-up?" for the non-aggregated request without re-reading his comment, which asks for it "in this PR … in both modes".
- The round-1 summary listed open items that I left out of my report: interop beyond bs/SRI UNVERIFIED, no reconnect/multi-miner/soak test, and the [feedback_lessons_gate_mechanism](feedback_lessons_gate_mechanism.md) "how would he reject this?" pass not run.

Eric, when this came out: "so it sounds like you missed a lot the first round".

**Why:** a "ready" verdict that omits known gaps makes Eric find them by asking. It's the same failure as the 11-17 gate.

**How to apply:**
- Before any "ready to push" or "solves the problem" statement, quote each reviewer request verbatim and mark it done / not done / deferred. Say plainly when one isn't done.
- Never inherit a scope deferral from a research or subagent summary. Re-read the reviewer's own text, and the repo's review rules (SRI AGENTS.md: judge by the expected outcome).
- Lead the report with UNVERIFIED items, unrun gate steps, and harness/equipment limits (what can only be mocked). Wins come after. Applies with [feedback_label_verified_claims](feedback_label_verified_claims.md).
