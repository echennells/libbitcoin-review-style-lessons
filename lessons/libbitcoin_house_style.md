---
name: libbitcoin-house-style
description: "evoskuil's code/comment style conventions for libbitcoin contributions — learned from #1874 review (apply BEFORE first push to avoid nit rounds)"
metadata: 
  type: feedback
---

evoskuil review conventions. Apply these to ALL libbitcoin-{system,server,network,…} contributions BEFORE the first push — they are house style, hard to guess a priori, and he WILL nit them line-by-line. Getting them right up front avoids the multi-push dribble that makes Eric look unfinished (esp. when a stale PR title lingers between pushes).

**FULL GUIDE (2026-06-10):** mined every evoskuil review comment across 17 repos → **`STYLE_GUIDE.md`** (8 sections, 160+ verbatim quotes+links: terminology, naming, types/const/refs, formatting, includes/structure, tests, idioms/PR-process). Raw DB: `voskuil_notes_raw.csv` (4579 comments) + `voskuil_notes_style.csv` (1298). Regenerate via `tools/voskuil_fetch.py` (needs a GitHub token in `GH_TOKEN`; 5000 requests/hr).

**STANDING INSTRUCTION (Eric, 2026-06-10): ALWAYS apply BOTH the mined guide AND the official wikis** — [Style-Guide](https://github.com/libbitcoin/libbitcoin/wiki/Style-Guide) + [Test-Guide](https://github.com/libbitcoin/libbitcoin/wiki/Test-Guide) — for any voskuil-bound work. Compared 2026-06-10: no conflicts; guide has a "Delta vs the official wikis" section listing wiki-ONLY rules (file skeletons + include ordering system→other→bitcoin sorted; ///=API doc //=commentary ////=disabled; case conventions; integer/narrowing discipline incl. test-subtraction-before-op; least-general BOOST helper; condition-left/expectation-right; `static_assert` for constexpr; fixtures). Wiki is dated (boost::filesystem) — current code + mined guide win on disagreement. One resolved pseudo-conflict: `return !ec;` is blessed despite "don't treat non-boolean as boolean" (that rule targets integers → `is_zero()`).

**#795-review idioms (2026-06-10, mined live — now in guide):** `add1(x)` not `x+1u`; `to_half(x)` not `x/2u`; `floored_subtract` for any top/height math (**store is highly concurrent — never assume top>height**); `possible_wide_cast`/`possible_sign_cast` family, never raw `static_cast`; negated literals `1_ni64` or `-(1_i64)`; MTP is STORED in each header's context field (single query, don't recompute BIP113 window); process-constants → local `static` (settings{net}.genesis_block.hash() per call = full block serialize+hash); `system::starts_with`/`trim_right` over hand-rolls; `return {};`, `for (size_t index{};...)`; shared_ptr bool op fine (`is_null()` = raw ptrs); test vectors = file-scope `constexpr` via constexpr utils (no runtime both-sides conversion, no uint256_t); multi-line braced initializers in tests are NOT "wrapping".

**Top-enforced beyond terminology:** never `const` on by-value params / always `const` on locals; pass non-trivial (incl shared_ptr) by `const&`; `auto`/`const auto`/`const auto&`; avoid acronyms+abbreviations (spell out; exceptions tx/HMAC); no `get_` on getters; 4-space indent no tabs; space after `for`/`if`/`,`; balanced braces, no braces on single-line scopes; blank line AFTER closing scope and BEFORE every comment; don't wrap test lines; test name `class__method__condition__expectation`, fully declarative (no loops/conditionals); don't pollute namespace (scope to class/.cpp; an .ipp is a header); no `using namespace` in headers; `return !ec;`; avoid try/catch (use error codes); out-params left/handlers last; truth in one place (no derivable config); one focused squashed PR, short title, explain why/how; generated code → libbitcoin-build first.

**Terminology:**
- **Never write "Core"** in code/comments. Use **"Satoshi"** for early prototype/consensus code, or **"bitcoind"** for the daemon/RPC behavior. (#1874: "Avoid the term 'Core', we consistently refer to 'Satoshi'…(or 'bitcoind')".)
- **Never write "scriptPubKey" as prose** — he calls it "a cryptic misnomer." Use **"output script"** in comments/text. BUT the literal JSON field key stays `"scriptPubKey"` (that's bitcoind's wire field name — the whole point of the compat layer; don't rename the key, only the prose).
- **"wtxid" of a coinbase is `null_hash`** — never call the displayed value "the real wtxid"; bs's null IS the protocol-correct wtxid. The bitcoind-displayed value = the "witnessed serialization hash." (His repeated correction; drove the `display_wtxid`→`witnessed_hash` rename.)

**Comments:**
- **Lead unfinished work with `// TODO:`** — don't bury deferred scope in prose.
- **Avoid explanations when the test/function NAME already says it.** Terse > verbose. Cf. existing one-liners like `// hash is computed property`. He trimmed an explanatory test header down to a vector-ID line + a TODO.
- No internal tracker refs (ECH-NN) in upstream code — separate ongoing lesson.
- **Unused params: `bool /* name */` IS acceptable upstream style — do NOT flag it as divergent.** The mined guide is silent on unused/anonymous-param spelling, and evoskuil writes the comment-named form himself: `bitcoin_uri.cpp:208` `set_fragment(const std::string& /* fragment */)` (his commit 5c0b0eb5) and `script.cpp:290,356` `bool /* bitcoind */`, both clean on libbitcoin-system master. Bare-unnamed (`uint32_t,`) and `BC_DEBUG_ONLY(name)` (when used in an assert) also occur; all three coexist. A grep scoped to ONE repo (e.g. libbitcoin-node) will wrongly read `/* name */` as "the only instance" → don't conclude divergence from a single-repo sample. (Caught 2026-06-26 over-flagging `bool /* witness */` in the node block-serialize review.)

**Process:** polish title + body + comments to these conventions and push ONCE. A force-push fixes code but NOT the PR title/body (those are GitHub-UI edits) — update all three together or the title lingers stale (#1874's title said "real witness hash" for hours after the code was reworded). See.

**2026-09-20 corrections from server#955 review (Fable review got two calls wrong):** (1) `max` is NOT flagged as an
abbreviation when it mirrors a protocol/JSON field — he renamed our test back to `…proof_count_exceeds_max…`; test families
in a file share a prefix (`proof_*`), match it. (2) Never assert protocol semantics ("the spec says X in requested terms")
without checking ElectrumX + Fulcrum behaviour — he did, they disagreed with us, and the sentence cost the PR a follow-up
commit. Reference-implementation behaviour outranks the prose spec in his review.
- **boost::json `emplace(key, "literal")` stores `true`**: the `const char*` argument binds to the bool constructor. Write `std::string{ "..." }`, as the codebase already does (bitcoind transaction `"next"` keys). A unit test on `allowed` misses this, so check the emitted value (caught 09-25 on PR#19 at runtime).

**2026-10-01 additions from system#2043 (AES-CTR, merged with 2 of his follow-ups):** vector casts REQUIRE vector-aligned storage (GCC takes alignment from the cast type even through loadu/storeu); load/store caller memory via byte-pointer `f::load<xWord>(const uint8_t*)` / `f::store(uint8_t*, xWord)`; say "vector aligned", not "word aligned". Tests that iterate a fixed set use `std::for_each(x.cbegin(), x.cend(), [&](size_t v){...})`, not range-for, with no explanatory comment above BOOST_AUTO_TEST_CASE. Perf claims need out-of-place + in-place, aligned + offset, and a named compiler (he runs MSVC + GCC). Fix the misleading contract or doc in the same PR. All mirrored into `STYLE_GUIDE.md` (cheat sheet + Tests + Other conventions) and principle 10 of `voskuil_design_principles.md`. See [feedback_perf_claims_scope](feedback_perf_claims_scope.md).

**Squash nuance (checked 2026-10-09; corrects the guide's "squash to a single commit"):**
- His squash requests are all from 2016–2021 ("squash the two commits to clarify history", "squash these four commits", "collapse these two PRs into a single commit"). Where the context shows, they target iterative commits and merge commits.
- Current practice: merged contributor PRs often have several logically distinct commits (pmienk 2/4/5/7 in Oct 2026, BOB450 2), and his own PRs are multi-commit (#2069 had 12).
- **Rule:** separate, self-contained commits, each with a house-style title, are fine. Never add "address review" or fixup commits; fold review changes into the relevant commit and force-push. No merge commits; rebase instead.

**2026-10-22 additions from system#2106 review ("Good find", then 6 style comments; mirrored in the guide):**
- **No conditional helpers in tests.** A helper taking a `bool` that branches is "a test condition exported to a helper to bypass the no test conditions rule". Split into unconditional tests or one helper per shape; data parameters are fine.
- **No macro sandwich.** A `BOOST_REQUIRE` with code lines directly above and below it is a sandwich: put a blank line after a mid-test assertion. Upstream rate is 1% (190/18,791).
- **Test helpers obey 80 columns** ("this isn't a test"). Only test-case bodies may run long. Wrap long braced inits as a multi-line list followed by a blank line.
- **No narration comments for a fix** ("The code clearly shows it"). He removes rationale comments in his own code too. An imprecise rationale comment misleads the reviewer: ours said "serialized after evaluation", so he concluded block validation was unaffected, when the consensus break is the lazily built taproot sighash between inputs of one tx. **State the exact mechanism in the PR body, and keep code comments out of it.**
- **Pre-push gate:** `python3 tools/lb_stylecheck.py <repo> <base>` (helper >80 col, sandwiched macros, conditionals in added test lines). He flagged one instance of each; fix every instance, push once.

**2026-10-23 additions mined from the Slack archive (every quote verified against the libbitcoin Slack archive; full text with permalinks in the guide's Tests/Comments/PR-process sections and design principles 11-17):**
- Design: no "hooks", extend through interfaces; never remove old behaviour (forks additive, flags for logic, settings for per-network values); a milestone is not a checkpoint; derive from store, no sidecars; index only for a named scenario; no new dependencies (boost is the last).
- Store/concurrency: allocate → write → link; **never read before writing** on hot paths; map pointers are short-lived (remap); "Ordering is the death of parallelism"; eventual consistency over locks; handlers invoked exactly once; no `std::stream` in hot paths; never hash twice; drop hot-path checks that only pay off in rare cases.
- "Defensive programming hides bugs"; assertions are not error handling; triage spec-vs-implementation first.
- Tests: 80% coverage is the release gate; vector suites miss what unit tests catch; prove each test reaches the change (flip); benchmark on the live network, control mmap caching, match bandwidth.
- Comments only for the counterintuitive; static classes over namespaces; group members by thread safety. (10-23: on merging #924 he cut 6 of our comments himself, commit f29604baa: narration of what the next lines do went, the one 'why' line stayed, shortened. Calibrated rule used for the 10-23 pass: in src/include keep only the premise a reader could not get from the code; drop 'so ...' consequences, comments restating an if/assert/next call, and header docs that duplicate the .ipp function comment (truth in one place); no comment before BC_PUSH_WARNING (127 of ~150 upstream sites have none); keep house idioms repeated per site (e.g. 'Invalid with unconfirmed_position signals no fault.'); leave fixture-describing test comments.)
- **He dismisses AI-generated findings ("most of these are bogus", 2026-05-12, on a Claude-generated list).** Our findings must arrive with a reproduction on current master and VERIFIED labels, never as a model-generated list.
- Policy "will fail" if unenforced: pitch limits as client protection or work bounds.

**10-23 macro-sandwich calibration (lb_stylecheck now checks whole assert BLOCKS, multi-line + lambda aware):** upstream origin/master: system 0 sandwiched assert blocks in 7488 test cases (strict, he flags it), network 284/2680, database 120/1314 (upstream itself does it, advisory only there). The old per-line check missed #2106 neutrino.cpp:3796-3797 (two REQUIREs between `const chain::context ctx` and `require_connected_filter(...)`), already present in r1 -> he will see it again. Rule: in system, blank line before AND after every assert block that has code on either side.

**Nested aggregate initializers — use the "open" form (10-24, learned from evoskuil's cafa434e on top of our merged #2106).** A multi-field aggregate initializer nested inside another (e.g. an `input{...}` element inside a `chain::inputs{...}` braced-init) must be written "open": opening brace on its own line, one field per line, closing brace on its own line — NOT compactly wrapped across two lines. He reformatted our test code this way post-merge (test/chain/transaction.cpp, test/wallet/neutrino.cpp). Example:
```
input
{
    point{ one_hash, 1 },
    script{},
    witness{ stack },
    max_input_sequence
}
```
not `input{ point{ one_hash, 1 }, script{}, witness{ stack },\n    max_input_sequence }`. A single-field or short scalar initializer can stay inline. Apply in test fixtures before first push to save him the cleanup.

**2026-11-22 sweeps (his commits "Reduce comment noise", "Remove narrating comments", "Balance braces, unwrap ternaries, wrap helpers", across all repos) — apply before any push:**
- Comments telegraphic: drop articles ("the", "a"), no narration of what the next lines do. One line if possible.
  - **Gate it mechanically** (missed on server#1244, 11-28: rule was here, he fixed it himself in 75ae2b2d): before push run
    `git show HEAD --format= | grep -E '^\+\s*//[^/]'` and make each `//` line one line, no "the/a/an/its", nouns as
    modifiers ("Miner maximum target floors channel difficulty and bounds channel target."). Re-run after ANY late review rewrite:
    the #1244 comment was rewritten in round 1 and never re-checked. `///` API docs may keep articles (his do).
- Never wrap a ternary or a long sub-expression: name the sub-expression on its own line.
- Multi-line braced initializer = open form (brace on its own line, balanced).
- Unstorable value pattern: `table::X::is_storable()` + a named `error::x_...` code tested at the write, assert it in the serializer. Not a consensus code from the store.
- Fault sites in node use one numbered code each (transaction1..); never reuse one for another failure.
