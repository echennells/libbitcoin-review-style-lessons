---
name: feedback-recheck-upstream-before-opening
description: "build#459 lesson: re-check upstream (open PRs, not just commits) IMMEDIATELY before opening anything — pmienk's #457 fixed the same CI break 90 min before we filed; parallel discovery is normal when a regen breaks everyone at once"
metadata:
  type: feedback
---

2026-09-18: build#456's regeneration broke topic-branch CI in every repo at once. I diagnosed it ~15:50Z, checked
upstream commits + issue #434, built and proved a fallback over ~7 h, and opened build#459 at 23:13Z. pmienk's
#457 (`continue-on-error` on dependency checkouts + install-script clone fallback) was OPENED 15:34Z and MERGED
21:45Z — I never listed open PRs, and I did not re-check before filing.

**Why:** a breakage that hits everyone is being fixed by the maintainers in parallel by construction. Hours of
verification between "diagnosed" and "filed" is exactly the window in which their fix lands. Eric: "how nuts is
that that he fixed it 90 minutes before we filed."

**How to apply:** the last step before `gh pr create` / issue comment / tracker filing is ALWAYS a fresh check of the
target repo: `gh pr list --state open` AND recent commits AND the linked issue, in that order — not just commits.
If a maintainer fix exists, pivot to testing THEIRS (they asked us to "kick the tires") and compare, instead of filing
a competitor. Pairs with [evoskuil_forward_implementation](evoskuil_forward_implementation.md) (is it on their forward path? — here it was, same day).
