---
name: feedback-request-evoskuil-review
description: "On every upstream libbitcoin PR, explicitly request evoskuil as reviewer — Eric says he hasn't been automatically seeing our PRs"
metadata:
  type: feedback
---

When opening an upstream libbitcoin PR (after Eric's per-item OK), request **evoskuil** as reviewer right after creating it:
`gh api -X POST repos/libbitcoin/<repo>/pulls/<n>/requested_reviewers -f 'reviewers[]=evoskuil'`, then verify with a GET on the same path.

**Why:** Eric, 2026-09-28: "apparently he hasn't been automatically been seeing our PRs." echennells is an org member, so the request is permitted (worked first try on network#924).

**How to apply:** it's part of filing, not an extra ask. `gh pr create`/`gh pr edit` can fail on the deprecated Projects-classic GraphQL field; use the REST `pulls` endpoints instead. Related: [feedback_prs_on_own_forks_only](feedback_prs_on_own_forks_only.md), [feedback_recheck_upstream_before_opening](feedback_recheck_upstream_before_opening.md), [feedback_pr_economy_upstream](feedback_pr_economy_upstream.md).
