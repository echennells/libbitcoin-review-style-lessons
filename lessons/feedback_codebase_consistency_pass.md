---
name: feedback-codebase-consistency-pass
description: "Before pushing a libbitcoin PR, run a codebase-consistency pass (diff vs sibling/analogous type), not just the style guide — most evoskuil review nits are match-the-existing-code, which a static guide can't enumerate"
metadata: 
  type: feedback
---

Before pushing any libbitcoin PR, run TWO pre-push passes, not one: (a) the style guide (STYLE_GUIDE.md, codified rules) AND (b) a **codebase-consistency pass** — diff the change against the SIBLING / analogous type and match its interface shape, idioms, section layout, and test-fixture placement.

**Why:** the style guide is a finite list of *codified* rules; it catches things that are written down (e.g. the "blank line before every comment" / comment-sandwich nit — which WAS in the guide and we skipped, an execution miss). It structurally CANNOT catch *unwritten* conventions. Most of evoskuil's review nits are "is this consistent with how we do things here" — match-the-existing-code, not abstract style — so the consistency pass is the higher-leverage net for "will he request changes." The two are complementary; the guide is necessary but not sufficient.

**How to apply (the pass that would've caught the #1905 round, all three findable, demonstrated 2026-07-07):**
- Find the sibling/analogous type you're mirroring and compare interface shape directly. On #1905 `transaction_view` we added one `to_data(writer&)` overload; the sibling `block_view.hpp:40-43` (and base `transaction.hpp`) declare the canonical trio under `/// Serialization.`: `data_chunk to_data(bool)`, `to_data(std::ostream&, bool)`, `to_data(writer&, bool)`. "Does transaction_view match block_view?" catches it in seconds — the most findable, staring at us in the file we were mirroring.
- Grep how an API is *called* elsewhere before picking a form. On #1905 we wrote `write_bytes({ begin, end })` (intermediate data_slice); the codebase uses `write_bytes(ptr, size)` essentially everywhere and `write_bytes({...})` almost nowhere — ours was the outlier. Both overloads exist (`byte_writer.hpp:91` data_slice, `:94` ptr+size); prefer ptr+size when already doing pointer math.
- Check test-fixture placement against the codebase (and against your own adjacent cases). On #1905 the test used a shared mock (`test::block2a`) in one case and defined a block inline in the next — self-inconsistent; shared test blocks live in `/mocks/blocks.*`.

**Make it a GATE, not an intention (added 2026-09-01).** The pass existed as a note and still got skipped on node#1106 (not_found overrides), which drew a CHANGES_REQUESTED for putting a version test in a `const bool` member instead of a derived protocol class — the pattern was in the sibling file (`protocol_block_out_70012`), the required mechanism was named in a TODO comment *on the line the diff deleted*, and the maintainer's own issue title said "overrides". So: before ANY push to a libbitcoin repo, produce visible output naming the sibling type compared against and the pattern matched, and let Eric approve it. **Eric's framing: "I'm controlling you, it's my rep not yours"** — the work goes up under his account and the reputational ledger with evoskuil is his, so a self-assessed pass that produces nothing to inspect is not a control.

Born 2026-07-07 from evoskuil's #1905 review (3 nits, all consistency-with-existing-code, none in the guide) contrasted with the #1071 comment-sandwich (in the guide, skipped). Eric's framing: "if I'd said 'look at the diff and make sure it's consistent with the codebase,' you'd have found these." Verified yes by running the pass. Related: [libbitcoin_house_style](libbitcoin_house_style.md) (the style guide + its pre-push discipline), [libbitcoin_dependent_pr_process](libbitcoin_dependent_pr_process.md).
