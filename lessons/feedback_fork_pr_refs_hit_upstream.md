---
name: feedback_fork_pr_refs_hit_upstream
description: Bare #N in a fork PR/issue body cross-references the PARENT repo's issue when the fork has issues disabled; the timeline event is permanent
metadata:
  type: feedback
---
On a fork with issues disabled (e.g. echennells/sv2-apps), a bare `#920` in a PR body resolves to the parent's issue (stratum-mining/sv2-apps#920). It posts a permanent "mentioned this issue in <fork>#N" event on the upstream issue's timeline. Editing the reference out afterwards does NOT remove the event (VERIFIED 2026-12-07: my fork PR #1 body edit put events on upstream #920 and #756).

**Why:** upstream actions need Eric's per-item OK ([feedback_prs_on_own_forks_only](feedback_prs_on_own_forks_only.md)), and this is one, created silently by a fork-only edit.

**How to apply:** in fork PR, issue and commit text, write upstream issues as plain text ("sv2-apps issue 920"), never `#N`, `owner/repo#N` or issue URLs, until Eric OKs the upstream filing. Commit messages pushed to a fork can do the same, so keep refs out of those too. Before any edit, grep the body for `#[0-9]`.
