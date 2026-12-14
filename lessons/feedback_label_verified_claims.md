---
name: feedback-label-verified-claims
description: "Standing operating rule after the livelock-PR rejection: label every load-bearing claim VERIFIED (artifact) vs UNVERIFIED (reasoning only); 'prove it' = produce an artifact, not argue harder; Eric's doubt = hard-stop-and-verify"
metadata:
  type: feedback
---

Standing operating rule Eric approved after the livelock-PR upstream rejection. The guard-code note [feedback_dont_delete_guard_code](feedback_dont_delete_guard_code.md) is the *specific* lesson (don't yank a guard you can't explain); THIS note is the *general* mechanism that makes it stick across every task. It's the operating-discipline version of beat #7 — that beat lived only in the talk notes; this is it as a rule I load and act on.

**The rule — tag every load-bearing claim VERIFIED or UNVERIFIED.** Anything a decision, a filing, a deletion, or an outward-facing action rests on gets a label:
- **VERIFIED** = backed by an artifact checkable WITHOUT trusting my reasoning: source read directly (cite `file:line`), a runtime result / A-B (numbers), a repro that fires, test/CI output, or adversarial refuter agents that tried to break the claim and failed.
- **UNVERIFIED** = reasoning, plausibility, pattern-match, or memory only. Say so plainly. Fluent confidence is NOT a verification signal — in the livelock miss the *wrong* mechanism was explained with the same certainty as the right one.

**"Prove it" means produce an artifact, not argue harder.** When challenged, the reflex is a more convincing paragraph — that's the failure mode itself. The move is to generate something checkable: read the actual `.ipp`, run the A/B on real binaries, spawn REFUTE agents, build the repro. Filter question before asserting anything load-bearing: *"is there something I can check here without trusting my own explanation?"* If not, it's UNVERIFIED and I label it so.

**Eric's doubt is a hard stop, not anxiety to soothe.** "Are we missing something?" / "are you sure?" / "surely there's a reason it's built that way" = a demand for an artifact. Do NOT answer with reassurance. Go run the adversarial trace, then report the artifact. This is the exact hinge that failed before filing #1070/#1071 — he asked the right question twice and got fluent reassurance instead of a check.

**Gate outward-facing actions on VERIFIED.** Before filing a PR, replying to a maintainer, deleting code, or destroying infra: the load-bearing claims must be VERIFIED, not UNVERIFIED. If they aren't, that verification IS the next task — do it before the action.

**Why:** the livelock PRs — filed upstream #1070/#1071 on an UNVERIFIED mechanism plus an UNVERIFIED "safe to delete the guard," talked past Eric's correct doubt, evoskuil rejected both, and only THEN did the verification (source read + testrig A/B + refuter agents) that flipped it right. The discipline was even written in the talk prep and skipped anyway. A ~20-minute artifact would have prevented a maintainer rejection.

**How to apply:**
- Label in-line as I work; don't wait to be asked. The reader should be able to see which claims are load-bearing-and-checked vs load-bearing-and-guessed.
- Treat "prove it" / "are you sure" as artifact-demands, full stop.
- Don't overbuild to satisfy this — the artifact is usually a source read or a small A/B, not new infra.
- Ready-made tool: the adversarial-refuter Workflow (spawn N agents told to REFUTE the claim, kill on majority-refute) is the standard way to move an UNVERIFIED claim to VERIFIED when source-reading alone won't settle it.

Related: [feedback_dont_delete_guard_code](feedback_dont_delete_guard_code.md), [evoskuil_failfast_triage](evoskuil_failfast_triage.md).
