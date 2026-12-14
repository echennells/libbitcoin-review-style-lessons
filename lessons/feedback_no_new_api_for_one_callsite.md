---
name: feedback-no-new-api-for-one-callsite
description: "network#8 lesson: before adding a predicate/API for a fix, check whether the maintainer's own existing predicate IS the branch's contract; set-equality of two predicates ≠ same concept"
metadata:
  type: feedback
---

On network#8 (socks `.onion` regression) the first cut added `is_named()` at two layers + 5 tests, then folded
evoskuil's fresh file-local `is_ip()` into it because the two sets were equal. Eric asked "you think that's right?
explain" — re-examination showed `is_ip` ("render as ip", `operator<<`) and the connector's numeric branch ("HAS an
ip": it calls `.ip().to_v4/v6()`) are different contracts that happened to coincide on reachable inputs. The right
predicate already existed in his vocabulary — `settings::connectable()` = `is_v4 || is_v6` — and the fix became
one file, +5/−2, touching nothing of his.

**Why:** a predicate for one call site is API he'd rather add himself; folding his two-day-old helper turns a bug
fix into a refactor of his code; and "same set today" is not "same concept" — review the branch's own contract
(what does the code inside the `if` require?), not the complement of a neighbouring helper.

**How to apply:** when a fix needs a classification, first grep the maintainer's own recent predicates
(`settings::`, `is_*`) for one that already expresses the branch's contract and reuse it verbatim. Only add API
when ≥2 consumers exist or he has asked. When Eric says "you think that's right? explain" — re-derive from the
contract, don't defend the diff. See [feedback_codebase_consistency_pass](feedback_codebase_consistency_pass.md), [feedback_label_verified_claims](feedback_label_verified_claims.md).
