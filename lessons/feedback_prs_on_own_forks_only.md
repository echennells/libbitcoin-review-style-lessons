---
name: feedback-prs-on-own-forks-only
description: "Open PRs only within Eric's own forks (echennells/*, branch → fork base); never open or push anything to the upstream repo (libbitcoin, shrec, etc.) unless explicitly told"
metadata:
  type: feedback
---

Open PRs only on our own forks (a fork-internal PR from a fix branch to the fork's base branch). Nothing goes to the upstream repo: no PR, no issue, no push.

**Why:** Eric decides what reaches upstream maintainers and when. He said this on 2026-09-24 about the UltrafastSecp256k1 OpenCL fix ("only open PRs on local forks nothing upstream"). It matches his earlier rules: don't file upstream without an explicit OK, and "don't push anything upstream to shrec".

**How to apply:**
- Stage the work as a PR inside echennells/<repo> (the pattern of the libbitcoin fork PRs #4, #5, server#17).
- Creating a new GitHub fork is outward-facing, so confirm before creating one.
- Keep tokens out of git URLs.
- Local clones keep the upstream push URL disabled.
- Related: [feedback_pr_economy_upstream](feedback_pr_economy_upstream.md), [feedback_recheck_upstream_before_opening](feedback_recheck_upstream_before_opening.md).

**Reaffirmed 2026-09-26 (Eric):** "don't file any upstream PRs without me, but you can to local forks." Upstream = anything on another owner's repo (shrec, libbitcoin): only on an explicit per-item OK (e.g. shrec#437 and the #436 comment were each OK'd). Fork-internal PRs in echennells/* are fine without asking.

**No upstream references in fork PR text or commits (learned 2026-10-14).** A fork PR body with `libbitcoin/libbitcoin-network#942` puts a permanent "echennells mentioned this" entry on the upstream PR's timeline, which editing the body does NOT remove (fork PR echennells/libbitcoin-network#15 left one on upstream #942 and #924). Write plain text like "upstream 942" in fork PRs, issues and commit messages; keep the `#N` form only in the upstream-bound draft file. This supersedes the 10-02 note in that said fork PRs must use the long form.

**Fork ISSUES are fine too (Eric, 2026-11-11):** "can you please file LOCAL issues on my github forks, PRs too if you want for any issues you find" (pre-release testing for evoskuil). So file confirmed findings as issues in echennells/* without asking per item. Still excluded: anything security-impact (private advisory, see), and anything upstream. Only `echennells/libbitcoin-server` has Issues enabled (checked 11-11); system/database/network/node forks have them off, and I did not change that setting. Fork masters were 305 commits behind upstream on 11-11, so a clean fork PR needs a fast-forward of fork master first (his call). See.

**2026-11-25 (Eric, on pre-release findings):** "keep it on my forks this is pre-release software its fine, I'm going to forward to vsokiul as soon as we have refined these". So for THESE items public fork PRs are OK despite the private-report policy on libbitcoin.org/security (I had raised it); Eric does the forwarding to evoskuil. Upstream still needs a per-item OK. **Why:** pre-release, and he carries that conversation. **How to apply:** refine + verify first, then fork branch -> fork base PRs; don't re-raise the policy for these four.
