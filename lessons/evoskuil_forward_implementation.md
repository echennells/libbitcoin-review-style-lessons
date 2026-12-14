---
name: evoskuil-forward-implementation
description: "STANDING CHECK on every libbitcoin finding: would evoskuil's own forward parity work surface this anyway? If yes it has no report value. Apply before filing, before prioritising, before re-testing."
metadata:
  type: feedback
---

## Apply this to EVERY finding, every time

Before filing, prioritising, or re-testing any libbitcoin/bs bug, ask:

> **Would his own forward work walk into this anyway?**

- **Yes → it has no report value.** Do not send it. It closes itself. At most, keep it as a
  checklist entry for re-testing later.
- **No → it is worth his time**, and only then does framing ([evoskuil_failfast_triage](evoskuil_failfast_triage.md))
  and PR economy ([feedback_pr_economy_upstream](feedback_pr_economy_upstream.md)) matter.

Three objective sub-questions settle it. None require guessing at his intent:

1. **Has he touched the relevant file in the last 30 days?** (`git log --since=30.days -- <file>`,
   or the GitHub compare API.) Non-empty means he is standing in that code.
2. **Does he already have a TODO or issue for it?** node#986 was his own TODO. server#877
   implemented exactly what one of our findings asked for. Check before assuming he doesn't know.
3. **Is it observable only from outside his workflow?** The five categories that qualify:
   - **defect in code he considers finished** — e.g. the Host header compares a bare
     hostname and rejects the RFC-legal `host:port`; building RPC features never walks into it
   - **differential** — only visible against bitcoind / Fulcrum / electrs
   - **adversarial** — malformed or hostile input he does not feed his own node
   - **environmental** — staging memory; behaviour on
     hardware/config he does not have
   - **real third-party client integration** — ord / electrs / Electrum actually starting

**Do NOT try to score this as a probability.** Attempted 2026-08-27 with a multi-agent
workflow assigning `self_discovery_prob` 0.0-1.0; abandoned as unmeasurable — there is no
model of his attention or reading. Eric's call and correct. The three questions above are a
*classification with evidence*, which is enough. Don't rebuild the scorer.

## Why the check exists (measured 2026-08-27)

He is not working a bug queue. He is methodically implementing bitcoind/Electrum parity, and
findings resolve as **collateral** when he reaches that part of the surface.

- Last 60 libbitcoin-server commits: **1 "Fix" verb vs 8 "Add/Support/Implement/Serve"**.
  Top verbs: Report, Split, Pin, Match, Distinguish, Add, Support, Serve, Navigate.
- **Seven ECH tickets closed in one day**, none ever reported to him:
  *"Support the query form of rest headers"*; *"Serve spent tx outputs at
  the bitcoind path and framing"*; *"Implement error code compat on c/s interfaces"*
  (#877); plus four more found fixed only by re-testing.
- 334 non-merge commits across 5 repos in 30 days (server 91, database 79, system 64,
  network 63, node 37).

Of 73 open libbitcoin tickets, roughly a dozen pass this check. The rest will close themselves.

## Where this sits in the triage sequence

1. **This check** — is it worth sending at all?
2. **Impact trace** — is it reachable in practice? (One finding was source-true and
   impact-wrong; so was another. Walk the consumer path before filing.)
3. **Framing** — root cause not symptom, never lead with DoS ([evoskuil_failfast_triage](evoskuil_failfast_triage.md))
4. **Economy** — ~150-word body, evidence to the issue tracker ([feedback_pr_economy_upstream](feedback_pr_economy_upstream.md))
5. **Style** — [libbitcoin_house_style](libbitcoin_house_style.md) and the prose checker

Related: [feedback_label_verified_claims](feedback_label_verified_claims.md).

## 2026-09-17 — it bit: the socks .onion finding, fixed by him 76 min after our fork PR
He committed `8ae4d88a6` "Connect named addresses by name through the socks proxy" at 03:30 UTC; our network#8 went
up 02:14. Same predicate (`is_v4 || is_v6`), plus the pool-path fix I'd flagged as "he'll hit it himself" (`efb5a41da`).
A day of QA/polish/force-pushes/image builds on a PR that was never going to have report value. Eric: "what a waste."
**Why the check missed:** I ran sub-question 1 (`git log --since`) on `connector_socks.cpp` ALONE (last touched 08-10)
and called it clear — but he'd touched `address.cpp` 09-15, `settings.cpp` 09-16, and pushed "Style, comments" on the
same FEATURE hours before. **The check is about the feature area he's in, not the one file the fix lands in.** A
continuous commit run on a feature (here: named addresses 09-15→09-17) = he WILL reach every consumer of it.
**Also: apply the check before investing in QA/polish, not only before filing.** If yes → run the harness, wait, retest
his fix. Related: [feedback_no_new_api_for_one_callsite](feedback_no_new_api_for_one_callsite.md).

## 2026-10-23 — again: startup TLS failure (fork network#18) superseded the same day
server#1085 (merged 09:57Z) defaulted safes for every service -> bs exits "failed to set tls certificate [admin]".
We fixed it in network (relax `tls_server::initialize_context`), fork #18 ~17:15Z. He pushed server 5eee67e9 "Disable
default service bindings." 18:19Z, then network#980 (bind_port/safe_port, merged 19:24Z) + server#1086 (ports default
only for bindings given without a port, chain-offset). Our change was also the WRONG LAYER: it turns an explicit
`safe` without a cert from a startup error into a silently missing listener (fail-fast regression).
**Rule:** a regression from his same-day change = he is mid-feature; fix at the layer that introduced it, and wait a few
hours / re-check his master before polishing. Never relax a lower-layer validation to accommodate a new upstream default.

## 2026-11-17 — it bit again: database#1082 (pool rows after compaction)
Sent with 7 others on Eric's OK. Sub-question 1 had flagged it (2 commits to `pool_index.ipp` in 30 days, plus his
11-16 compaction rewrite) and I recommended sending anyway because the 11-16 rewrite kept the bug. evoskuil (relayed by
Eric, 11-17): "pool is about to be replaced, so I'd drop that one without review." **Lesson: an area he rewrote in
the last few days is about to be rewritten again — a fix there has no review value even if the bug survived his last
pass.** For such code, keep the fix in our own builds and re-test the bug on his replacement instead of sending a PR.
**Correction 11-18:** "drop that one" meant database#1082 only. I extended it to node#1267 by analogy, after noting
its node half (archive-gated admission) was not pool code; he reopened #1267 as "a good one, with easy fix" and fixed
it the same evening. **Scope a maintainer's "drop X" to exactly X; an adjacent item needs its own evidence.**
**11-18: when he writes the design in an issue, he implements it himself.** node#1267: design comment 00:33Z, his fix
commit e072a8832 at 00:40Z. node#1268 (his issue, from our rejected PR) and network#1046 got equally detailed designs
and sit in code he is changing (tx chaser in his unmerged pool rewrite; dispatcher aliases 11-14). Don't offer PRs for
an issue he has designed; our part is to verify once his fix merges. (I suggested asking; Eric: "why do you think he
does? those are the issues?")
