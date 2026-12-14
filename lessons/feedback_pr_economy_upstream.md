---
name: feedback-pr-economy-upstream
description: "Eric's rule for libbitcoin PRs — minimal body, reviewer-facing facts only; evidence/provenance belongs in the issue tracker, not on the PR"
metadata: 
  type: feedback
---

**Anything evoskuil will read must be as short as it can be and still be complete.** Eric, 2026-08-15,
on fork network#3: "way too many words... we have to be respectful of voskuil's time, it should only
have necessary information, backstory isn't needed unless it's relevant."

**Why:** review attention is the scarce resource. A long body reads as unfinished thinking, and it
buries the two or three facts that decide whether the change is accepted. Calibration point:
evoskuil's own commits on master are overwhelmingly **title-only, no body at all** (`git log
upstream/master --format=%b` is mostly empty).

**How to apply:**
- Target ~150 words. network#3 went 700 → 152 and lost nothing a reviewer needs. Body = the
  mechanism (why/how the change fixes it, which the style guide requires), plus any single open
  question for him. Nothing else.
- **No "a different fix is fine / open to your approach" lines.** Eric 2026-11-26 (network 24): "dont' say in the
  text a different change is fine, he knows that". Maintainer always can redo it; saying so is filler.
- **Cut from PR bodies:** fork-PR history ("supersedes #1"), commit archaeology (which upstream
  commit introduced it), backtraces, enumerated call-site lists, private SHAs from our boxes,
  runtime A/B narrative, and any "verified, exactly as described" self-confirmation.
- **Don't post runtime-evidence comments on your own PR.** Deleted one from network#3 (103 words,
  Aug-6): it duplicated a body clause, cited fork SHAs, and referenced a fork PR by number
  (`libbitcoin-node#4`) that reads upstream as a different PR. Archived privately.
- **Evidence goes to the issue tracker**, which is the audit trail; the PR is a request for a decision.
- Re-verify every file:line citation against **current upstream master** before posting — a stale
  line number costs exactly the time this rule protects.
- Watch the drafts: `corrections/pr_network4_body.md` is 1254 words and must be cut before it posts.

Related: [libbitcoin_house_style](libbitcoin_house_style.md) (his mined conventions incl. short titles, explain why/how),
[feedback_label_verified_claims](feedback_label_verified_claims.md).
