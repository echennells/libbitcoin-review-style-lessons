---
name: voskuil-design-principles
description: libbitcoin architecture/design-rationale companion to the style guide — apply when designing a fix or defending a PR to evoskuil
metadata: 
  type: reference
---

`voskuil_design_principles.md` — the **architecture companion** to
[libbitcoin_house_style](libbitcoin_house_style.md) (`STYLE_GUIDE.md`). Style guide = surface conventions
(apply before push); this = evoskuil's *design reasoning* (apply when designing the fix /
defending the PR). Seeded from the PR#4 non-witness block-serialize dispute.

Headline principles: (1) the store is an agnostic byte-retainer, policy lives in mutable
layers above it; (2) **never assume node-identity, store-form, and wire-form are aligned** —
bitcoind glues them, libbitcoin keeps them independent/mutable; (3) serialization is
parameter-driven, never object-driven (the `witness` arg *functions* = strip, never
advisory); (4) trust the data not a flag (content-detect witness); (5) downgrade-only —
strip down, never manufacture; (6) a guard rejecting a mismatch is often a missing
capability in disguise (remove the false invariant AND implement the strip); (7) review the
TYPE's contract not the one live callsite; (8) "it's an onion" — surface-correct fixes hide
wrong layers, be exhaustive in witness/store/serialize zones; (9) settle subtle serialization
questions with round-trip + bitcoind-differential tests, not argument; (10, added 10-01 from system#2043) **fix the layer that lied**: when a lower layer's documented contract made the bug look safe (array_cast "vector casts are safe through unaligned intrinsics"), the PR corrects the contract, adds the missing primitive to every backend (byte-pointer f::load/store), and lists every other site relying on the false belief. A call-site workaround is only part of the fix.

Recurring failure mode it guards against: importing a bitcoind simplifying assumption (fixed
identity, store==send, flag==truth) into a codebase whose value proposition is *not* making
those assumptions.

**On POLICY (his X posts):** "Libbitcoin imposes no policy and allows any conflicting txs, as long as fees are sufficient to guard against DoS. The only policy that ever made sense is consensus." (2026-03-18). "I ignore policy altogether… We implement fee mins for DoS protect, that's all." (2026-03-26). "policy is dumb… consistent and public for over a decade" (2026-03-30). Broadcast problems are "a client problem" (2026-01-06).
→ **Never pitch Core policy/default safety caps (maxfeerate default, burn cap, standardness, datacarrier) as bs defects.** Frame as interface fidelity instead: "accepts parameter X and silently ignores it".
→ **Also don't propose Core *designs* as fixes (Eric 2026-10-02, after I pitched Core addrman attempt-counting/IsTerrible for pool retry limits): "maybe voskiul doesn't like that... be careful here lets just stick to what he said."** Scope fixes to evoskuil's own stated rule/words (e.g. #924: "any failure that's not attributable to the address itself"); Core comparisons stay in our private notes unless he asks.

**11-18 lessons from node#1265 / node#1266 (both rejected):**
- **bitcoind behaviour is not protocol.** node#1265 accommodated bitcoind reverting to inv for a sendheaders peer;
  he rejected it as "bad bitcoind behavior that we do not want to emulate. It's not a protocol requirement." Frame
  P2P interop findings by the BIP's requirement, never by what bitcoind happens to do. (His reply argued the sending
  side; the PR was the receiving side. Note the distinction in the body up front if such a case is raised again.)
- **A check on one strand does not close a race with a writer on another.** node#1266 added `is_associated` before
  the write in `handle_receive_block`; the compact path writes on the tx chaser's strand, so both can pass the check
  before either writes. "0 faults in 14 runs of 60 cycles" narrowed the window and proved nothing. A race fix needs a
  single claim (his design: atomic test-and-set latch on the header link owned by the chaser, node#1268). Before
  proposing a guard, name the strand of every writer.


**Index note (moved here from MEMORY.md on 2026-11-22):** 11-18: bitcoind behaviour ≠ protocol; a check on one strand does not close a cross-strand race.
