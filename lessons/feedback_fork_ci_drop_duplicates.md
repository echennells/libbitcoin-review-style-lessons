---
name: feedback-fork-ci-drop-duplicates
description: "Fork CI: each libbitcoin push to a fork PR branch is tested twice (push + pull_request); drop the push run right after pushing. Don't buy credits; macOS cap is 5"
metadata:
  type: feedback
---

Eric (11-25, "ci ... this is ridiculous", then "drop the duplicates"): after pushing a `fix/*` branch that has a fork PR,
cancel the push run (and any `base/*` push run) at once, so only the pull_request run tests the commit.

**Why:** the workflows run on every push to `**` and again on the PR. Six PRs = ~250 jobs, ~160 runner-hours, half duplicate;
they filled the account's 40 slots and also blocked supply-chain CI. Later the limit was the 5 macOS slots.

**How to apply:** push -> `gh api -X POST .../actions/runs/<push run>/cancel`. A cancelled run leaves red checks on the PR:
save its logs, then delete that run (done 11-25 for 3 runs; logs in gate-20261125/retest-1125-masters/ci-logs/). Keep push
runs that already finished green. The PR run skips the `warnings` job by design (push only). Re-push rebases only when Eric is
about to forward. Public repos: minutes are free, so credits don't help; Pro = 40 jobs / 5 macOS, Team = 60 / 5 macOS.
Watch detached (`setsid nohup`), since background tasks die on session restart.
