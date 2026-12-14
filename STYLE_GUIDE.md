# Eric Voskuil (evoskuil) — libbitcoin review style guide

Mined **2026-06-10** from **4,579** public review/issue comments by [@evoskuil](https://github.com/evoskuil) across **17 libbitcoin repos** (1,298 style-flagged), distilled by theme. Every rule below is backed by verbatim quotes with links to the exact review comment.

- **Raw database:** `voskuil_notes_raw.csv` (all 4,579 comments) · `voskuil_notes_style.csv` (1,298 style-flagged)
- **Voskuil's own canonical guide:** <https://github.com/libbitcoin/libbitcoin/wiki/Style-Guide> — this document is the *enforced* version: how he actually reviews, not just what's written down.
- **Why he cares:** *"we work hard on this because it is a development library and the source is meant to educate."* ([network#61](https://github.com/libbitcoin/libbitcoin-network/pull/61#issuecomment-253006660))
- **Scope — this is not only a code guide.** It governs **everything sent to evoskuil**: PR titles and bodies, issue titles and bodies, and review comments. He reviews prose the same way he reviews source, and flags verbosity in a bug report as readily as in a header.

---

## ⚡ Cheat sheet — check these before every PR

**Terminology** (the one that bit #778)
- Never **"Core"** → use **"Satoshi"** (early/consensus code) or **"bitcoind"** (the daemon).
- Never **"scriptPubKey" / "scriptSig" / "segwit" / "segregated"** in prose → **"output script"**, **"input script"**, **"witness"**. p2sh → **"embedded"**.
- Lead unfinished work with `// TODO:`. Don't write comments redundant with the code; skip explanations the name already gives.

**`const`**
- **Never** `const` on by-value (non-ref) parameters — it's a copy, helps no one.
- **Always** `const` on local/member variable declarations.
- Pass non-trivial params (incl. `shared_ptr`) by **`const&`**.

**`auto` & copies**
- Use `auto` / `const auto` for locals. Use `const auto&` in range-for and on `*it` to avoid silent copies.

**Naming**
- Spell it out — avoid acronyms & abbreviations (`idx`→`index`, `cur_`, `db`, `rec`). Common exceptions only (`tx`, `HMAC`).
- No single-letter vars; no Hungarian / type-in-name (`sp_`, `_ptr` except where the smart-pointer distinction matters); no `get_`/`retrieve_` on getters (bare noun).
- Don't repeat the namespace/class in a symbol name. One class/enum per file; class name matches file name. Name every magic number.

**Formatting**
- 4-space indent, never tabs. Space after `for`/`if`/`while`/`switch` (not functions) and after `,`. Balanced braces; **no** braces on single-line scopes. Blank line **after** a closing scope and **before** any comment. Avoid floating/vertical alignment. Don't wrap until 80 chars — and **never wrap test lines**.

**Tests**
- Name: `class|file__method__condition__expectation` (e.g. `transaction_database__store2__multiple_transactions__success`).
- Small (one behavior), fully **declarative** (no loops/conditionals except looping external vectors), typed literals (`1u`). Know the taxonomy: Unit / Component / Functional / Acceptance. Add unit coverage for every new class.
- **No conditional helpers.** A test helper that takes a `bool` and branches (`key_path_first ? 1 : 0`, `if (truncated)`) is a test condition moved out of sight, and he rejects it as such. Write separate unconditional tests, or unconditional helpers (one per shape); data parameters are fine (`taproot_tx(stack)`).
- **No macro sandwich.** A `BOOST_REQUIRE` with code directly above and below it is a "macro sandwich". Leave a blank line after a mid-test assertion. Upstream: 190 of 18,791 test macros (1%) are sandwiched.
- **Helpers are source, not tests.** Only test-case bodies are exempt from wrapping. Static helpers, fixtures and file-scope functions in test files follow the 80-column rule ("line length (this isn't a test)"). Wrap a long braced init as a multi-line list followed by a blank line (`test/machine/program_verify.cpp:34`).

**Structure & idioms**
- Don't pollute the namespace — scope helpers to a class or keep them in the `.cpp` (remember an `.ipp` is a header). Prefer a private `static` method to a file-scope function. No `using namespace` in headers. Keep third-party headers out of public headers.
- Simplify boolean returns (`return !ec;`). Avoid exceptions/`try`-`catch` — use error codes; never abandon error handling. Don't initialize out-values on failure. Out-params left, handlers last. Use system math helpers (`is_zero()`, `add1()`) over raw operators. Avoid unsafe C funcs (`memcmp`, `strtoul`, `wcscmp`).
- Don't pass redundant/derivable config (object already exposes it); **truth in one place**; logic out of settings classes.

**PR process**
- One focused, non-breaking PR; squash to a single commit; short descriptive commit/PR titles. Explain **why/how** a change fixes the problem (observed behavior isn't enough). Changes to generated code go to **libbitcoin-build** first.
- **Titles are one line — this applies to issues too, not just PRs.** Keep bodies terse; his own issues are a sentence and a link. Section headers, bold lead-ins and tables on a bug report read as machine-generated and he will say so.
- **Report the defect, not the commit that exposed it.** A latent fault made fatal by a later change is attributed to the fault. Naming the revealing commit points the fix at the wrong place, and he will re-attribute it for you.
- **Two implementations of one thing: delete one, never reconcile them.** "Truth in one place" covers types, not just config. Fixing both copies entrenches the duplication — before patching a type, check whether an equivalent exists in a lower layer, because the fix may belong there or the type may be stale.
- **Performance claims need his matrix.** Before writing "no cost" or "~N%", bench out of place AND in place, aligned AND offset, and name the compiler. He benchmarks MSVC (stork) and GCC (neidermeyer); one GCC run is not "unchanged" (system#2043: our "VAES unchanged" was +75% in place on MSVC).
- **Fix the contract that caused the bug, in the same PR.** If a doc comment or helper contract made the bug look safe (system#2043: `array_cast.hpp` said vector casts were safe through unaligned intrinsics), correct it, and the comments that repeat it, alongside the code fix. If the fix works around a missing primitive, add the primitive to every backend rather than writing a local workaround.
- **Don't narrate a fix in comments.** "No need to narrate the change. The code clearly shows it being reset on destruct." He deletes rationale comments in his own code too (system f7d2c9ae8 "Remove comments.", 10-22). Fix contract docs (`///`) where they were wrong; don't add `//` prose that explains why the new code exists. A rationale comment that scopes the bug imprecisely is worse than none: ours said "serialized after evaluation", and he concluded that block validation was unaffected (system#2106).
- **Comments are for the counterintuitive only:** *"I only use comments to describe things that are counterintuitive in the code, for people who are generally familiar with it. An explanation of how it actually works belongs somewhere else."* ([2021-04](https://libbitcoin.info/slack/2021/04/#p1618921038265200))
- **Static classes over namespaces** for helper sets, so they can have private and protected members ([2025-05](https://libbitcoin.info/slack/2025/05/#p1747535420000739)). **Group class members by thread safety** ([2025-01](https://libbitcoin.info/slack/2025/01/#p1736116852714559)). **Debug info stays out of the public API** ([2020-01](https://libbitcoin.info/slack/2020/01/#p1579096825040500)). **Hash byte order is presentation only**: keep reversed display order out of internals ([2018-08](https://libbitcoin.info/slack/2018/08/#p1534992742000100)).

---

## Comments & terminology

**Put a blank line before every comment line** (most-recurring rule by far). A comment jammed directly under the preceding statement is what evoskuil calls a **"comment sandwich"** — always leave a blank line above so the comment *leads* the code it describes.
> Style: whitespace (line) before comment line. — [system#947](https://github.com/libbitcoin/libbitcoin-system/pull/947#discussion_r187417475)
> Style: precede comment lines with empty line. — [system#1126](https://github.com/libbitcoin/libbitcoin-system/pull/1126#discussion_r315130425)
> Style: blank line before comment. — [database#247](https://github.com/libbitcoin/libbitcoin-database/pull/247#discussion_r244517464)
> Style: avoid a comment line adjacent to a previous line (comment sandwich). — [node#1071](https://github.com/libbitcoin/libbitcoin-node/pull/1071#discussion_r3533062867) (our own POST fix; he fixed it himself in `700cf2e6` before merging)

**Avoid the Core script-type alphabet soup — never "scriptPubKey"/"scriptSig"/"segwit"; use accurate terms ("output script", "witness", "embedded" for p2sh).**
> Avoid the `scriptPubKey` cryptic misnomer, refer to this as the output script. Avoid the term "Core", we consistently refer to "Satoshi" for early prototype/consensus code (or "bitcoind" as you have above). If there's unfinished work lead a comment with // TODO:... Generally avoid explanations in comments if the name of the test is sufficient. — [system#1874](https://github.com/libbitcoin/libbitcoin-system/pull/1874#discussion_r3385243893)
> As a matter of style we try to avoid acronyms and abbreviations, with a few very common exceptions. The script-type alphabet soup from Core is generally avoided in favor of more explicit, descriptive and more accurate terms. segwit is rarely if ever used, instead we refer to "witness". Segregated is a redundant term. p2sh is generally referred to as "embedded" scripts (they are extracted from data). We also don't use scriptsig and scriptpubkey (for example), since both are inaccurate. — [system#1292](https://github.com/libbitcoin/libbitcoin-system/pull/1292#discussion_r1064077065)

**Never say "Core" — use "Satoshi" for early prototype/consensus code or "bitcoind" for the daemon.**
> Avoid the term "Core", we consistently refer to "Satoshi" for early prototype/consensus code (or "bitcoind" as you have above). — [system#1874](https://github.com/libbitcoin/libbitcoin-system/pull/1874#discussion_r3385243893)
> Don't abbreviate hex, describe encodings, refer to Satoshi or redundantly to genesis. — [node#373](https://github.com/libbitcoin/libbitcoin-node/pull/373#discussion_r212138152)

**Don't write comments redundant with the code; avoid explanations when a name already says it.**
> There are thousands of things you might find interesting about the code, writing comments that are redundant with the code is counterproductive. — [node#423](https://github.com/libbitcoin/libbitcoin-node/issues/423#issuecomment-436086291)
> Generally avoid explanations in comments if the name of the test is sufficient. — [system#1874](https://github.com/libbitcoin/libbitcoin-system/pull/1874#discussion_r3385243893)

**Don't use misnomers; a method's name must match what it does, and avoid in/out conflation.**
> This is a query/store method misnomer. All of the `to_` methods should be simple link translations. This is actually a `get`. — [database#804](https://github.com/libbitcoin/libbitcoin-database/pull/804#discussion_r3350934256)
> Avoid using the `out_` prefix for an in parameter. — [system#1118](https://github.com/libbitcoin/libbitcoin-system/pull/1118#discussion_r305558760)

**No Hungarian / type-encoding prefixes — that's "Satoshi's Hungarian naming."**
> Satoshi's Hungarian naming is creeping in: `sp_`. :o — [database#804](https://github.com/libbitcoin/libbitcoin-database/pull/804#discussion_r3336523377)

**Lead unfinished work with `// TODO:`.**
> If there's unfinished work lead a comment with // TODO: — [system#1874](https://github.com/libbitcoin/libbitcoin-system/pull/1874#discussion_r3385243893)

**Use consistent sentence-style comments (leading cap, trailing period).**
> Use consistent sentence comment style: // Index block as confirmed. — [database#243](https://github.com/libbitcoin/libbitcoin-database/pull/243#discussion_r243707536)
> Style: use sentences (leading space, leading cap, period) in comments. — [network#61](https://github.com/libbitcoin/libbitcoin-network/pull/61#discussion_r82547253)

**For property methods, name the parameter `value`** (the descriptive name is redundant with the property).
> For property methods I generally just use "value" for the parameter since the parameter name is redundant with the property name. — [system#1023](https://github.com/libbitcoin/libbitcoin-system/pull/1023#discussion_r216143555)

**When code requires a non-obvious carve-out, add a comment explaining it.**
> Please add comment that explains the exclusion(s). — [system#1150](https://github.com/libbitcoin/libbitcoin-system/pull/1150#discussion_r339827757)

**Comment code out to retain context rather than deleting it outright.**
> Could you instead comment these out so that we retain the context? — [build#100](https://github.com/libbitcoin/libbitcoin-build/pull/100#issuecomment-327274626)

---

## Naming & identifiers

**Avoid acronyms — spell identifiers out** (even common ones, unless part of a widely-used name).
> Especially given that `inches_per_meter` is used below, this should be `dots_per_inch`. We generally try to avoid even common acronyms as a matter of style unless there is a compelling reason to accept one. — [system#367](https://github.com/libbitcoin/libbitcoin-system/pull/367#discussion_r53571514)
> Avoid acronyms (db) ... We make a few exceptions for common use terms (like tx). — [database#233](https://github.com/libbitcoin/libbitcoin-database/pull/233#discussion_r228616676)
> Style: avoid acronyms, cryptic names and/or single letter vars (HMAC is okay as it's part of a widely used name). — [system#846](https://github.com/libbitcoin/libbitcoin-system/pull/846#discussion_r154856504)

**Avoid abbreviations — write the whole word** (`cur_`, `iter`, `uniq`, `idx`, `min`/`max`).
> Avoid abbreviations (`cur_`). No space prior to `:`. — [system#631](https://github.com/libbitcoin/libbitcoin-system/pull/631#discussion_r92953956)
> min/max should not be abbreviated (see existing config). This applies to internal settings as well. — [node#373](https://github.com/libbitcoin/libbitcoin-node/pull/373#discussion_r212136050)
> style: avoid contractions (idx) - just use `index`. — [system#1791](https://github.com/libbitcoin/libbitcoin-system/pull/1791#discussion_r2920007677)

**Avoid single-letter and cryptic variable names — name by meaning.**
> vcount, lcount, ncount, tcount, sbase, lbase, tbase, vbase all violate naming conventions. What is implied by v, l, n, t, s? — [system#1791](https://github.com/libbitcoin/libbitcoin-system/pull/1791#discussion_r2919973106)
> Style: avoid ambiguous variable names. I.e. use "ring" here vs. "i". — [system#947](https://github.com/libbitcoin/libbitcoin-system/pull/947#discussion_r187422653)

**Avoid ambiguous/vague/overloaded names — prefer a precise word** (don't overuse "raw", "net").
> Avoid acronym `rec`, is this `recording`, `recovery` or something else? — [system#367](https://github.com/libbitcoin/libbitcoin-system/pull/367#discussion_r53571517)
> Try to avoid overuse of the term "raw", which can be ambiguous and overloaded. If you mean a byte buffer, then we typically use chunk or data by convention. — [database#804](https://github.com/libbitcoin/libbitcoin-database/pull/804#discussion_r3336624711)

**Don't put "type" in type names** (the class name matches the data-type name).
> Style: try to avoid naming types with "type". ... In this case it should be simply "electrum". — [explorer#516](https://github.com/libbitcoin/libbitcoin-explorer/pull/516#discussion_r154862426)
> Avoid use of "type" in types. `bc::wallet::electrum::seed` should be sufficient. Avoid the "segwit" acronym, instead use `witness`. — [system#846](https://github.com/libbitcoin/libbitcoin-system/pull/846#discussion_r154863126)

**Don't encode the type in the variable name** (no Hungarian; `ptr` only where the smart-pointer distinction matters).
> We consistently use `ptr` for smart pointers where the distinction is important. ... I'd like to avoid proliferation of type identifiers in variable naming (see the Hungarian mess). — [system#1126](https://github.com/libbitcoin/libbitcoin-system/pull/1126#discussion_r315180634)

**Name by intent — self-documenting booleans/enums, named values over magic numbers.**
> If you have a binary condition to represent, it should be named and represented as such. Overloading is a common source of complexity. — [system#1139](https://github.com/libbitcoin/libbitcoin-system/pull/1139#discussion_r323805225)
> `magic_numbers[index]` - creative yet ineffective. The point of naming magic numbers is to eliminate the magic. This is still magic. ;) — [system#1118](https://github.com/libbitcoin/libbitcoin-system/pull/1118#issuecomment-517970407)

**Getters take the bare noun — no `get_`/`retrieve_` prefix.**
> The naming convention for getters is simply `zeromq_endpoint()` (no `retrieve_`) and `service()` (no `get_`). — [server#449](https://github.com/libbitcoin/libbitcoin-server/pull/449#discussion_r194960338)

**Name should match the thing — one class/enum per file, class matches filename; names reflect actual behavior.**
> Class should match file name. Also as a rule we try to limit to one class or enum per source. Suggest naming the class `silent_payment`. — [system#1856](https://github.com/libbitcoin/libbitcoin-system/pull/1856#discussion_r3350210096)
> Title a bit misleading. This is just a push of 11 blocks in sequence (no fork). I'd rename to `emits_top_height`. — [server#784](https://github.com/libbitcoin/libbitcoin-server/pull/784#discussion_r3382682932)

**Prefer namespaces over prefixes to avoid conflicts.**
> I don't see the rationale for using the `qr_` prefix in the `bc` namespace as opposed to using the `bc::qr` namespace as below. ... this approach is inconsistent with libbitcoin style. — [system#367](https://github.com/libbitcoin/libbitcoin-system/pull/367#discussion_r53571518)

**Prefix altcoin-only forks with a chain identifier.**
> To resolve the naming conflicts above I recommend the approach of prefixing altcoin-only forks with a chain identifier, eg: `forks.ltc_time_warp_patch = false;` — [server#792](https://github.com/libbitcoin/libbitcoin-server/pull/792#discussion_r3369801476)

---

## Types, `const` & references

**Never use `const` on by-value (non-reference) parameters.** A copied parameter's `const` doesn't affect the caller, only needlessly constrains internals.
> As a matter of style we never use `const` on non-ref parameters. Since these are always copies it does not affect the caller, but limits internals, which is not necessary. — [system#1117](https://github.com/libbitcoin/libbitcoin-system/pull/1117#discussion_r303197350)
> Don't use const for non-ref parameters (see other places too). — [server#502](https://github.com/libbitcoin/libbitcoin-server/pull/502#discussion_r245201582)

**Always use `const` on variable (non-parameter) declarations.**
> FWIW we always use const where possible in variable (vs. parameter) declarations because it declares that the intent is the variable not change in the scope ... (ie provides some type safety value). — [system#947](https://github.com/libbitcoin/libbitcoin-system/pull/947#discussion_r188391379)
> I think this can be `const` (always preferred). — [system#1126](https://github.com/libbitcoin/libbitcoin-system/pull/1126#discussion_r315126793)

**Pass non-trivial / small objects by `const&` to avoid copies** (including `shared_ptr`).
> Avoid parameter copies by always using `const short_hash& hash` idiom). When a copy is required, make it internally for the sake of consistency. — [system#1118](https://github.com/libbitcoin/libbitcoin-system/pull/1118#discussion_r307572309)
> Use the convention of passing small objects as `const&` ... A `std::shared_ptr<T>` copy increments the reference count (for no reason here, and hits a shared lock). A const& just passes the address. — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#discussion_r3382880835)

**Use `auto` / `const auto` for local declarations** (and often eliminate the typedef).
> Style: use `auto` where possible (and can probably just eliminate the typedef). — [system#947](https://github.com/libbitcoin/libbitcoin-system/pull/947#discussion_r187421467)
> Style: use `const auto`. — [system#947](https://github.com/libbitcoin/libbitcoin-system/pull/947#discussion_r187422021)

**Bind ranges/elements by reference, not copy — `const auto&`.**
> This is a copy of the input, should be: `const auto& input = **it;` — [system#1292](https://github.com/libbitcoin/libbitcoin-system/pull/1292#discussion_r1064085004)
> Agree, but should be: `for (const auto& value: values)` — [system#890](https://github.com/libbitcoin/libbitcoin-system/pull/890#discussion_r166863151)

**Prefer `uint8_t` over `unsigned char`.**
> Style: use `uint8_t` vs. `unsigned char` (the type of `data_chunk`). — [system#367](https://github.com/libbitcoin/libbitcoin-system/pull/367#discussion_r53571592)

**Avoid `long`; use `size_t` for arbitrary counts.**
> Also note that `long` is 32 bit in msvc builds ... which generally means it should be avoided. — [system#10](https://github.com/libbitcoin/libbitcoin-system/pull/10#discussion_r12555513)
> style: use size_t for arbitrary counts (no reason to chose a width here). — [system#1791](https://github.com/libbitcoin/libbitcoin-system/pull/1791#discussion_r2920085030)

**Don't combine an explicit width type with a width suffix; prefer defaults / value-init `{}`.**
> style: the `uint32_t` and `##u` suffix are redundant, use either ... or `19_u32` ... or `19u` if a specific width is inconsequential. — [system#1791](https://github.com/libbitcoin/libbitcoin-system/pull/1791#discussion_r2919961341)
> style: use default: `size_t run_start{};` — [system#1791](https://github.com/libbitcoin/libbitcoin-system/pull/1791#discussion_r2920069699)

**Avoid raw and `unique` pointers; never take a reference to a pointer.**
> We don't use unique pointer anywhere. It always seems preferable to use shared pointer and explicitly dump the pointer where desired. ... I would generally avoid its use in any public interface as well. — [system#1126](https://github.com/libbitcoin/libbitcoin-system/pull/1126#discussion_r315012624)
> Avoid using ref for pointers. — [server#449](https://github.com/libbitcoin/libbitcoin-server/pull/449#discussion_r179766917)

**Avoid C-style arrays; prefer `std::array`.**
> we generally try to avoid C-style arrays, suggest: `std::array<secp256k1_pubkey, 2> keys{};` — [system#1856](https://github.com/libbitcoin/libbitcoin-system/pull/1856#discussion_r3350313729)

**Avoid single-letter type names** — name template params for their constraint.
> Avoid single letter symbols: `T`, suggest `Integer` or `Unsigned` (see `enqueue<Unsigned>`). — [protocol#174](https://github.com/libbitcoin/libbitcoin-protocol/pull/174#discussion_r175576888)

**Keep `using` vs `typedef` consistent by context** — no `using` aliases in headers; prefer `using` over `typedef` in `.cpp`.
> We have avoided `using` ... in class definitions (and headers generally, as free aliasing in headers leads to insidious namespace conflicts). We avoid `typedef` in implementation, preferring `using` in that context. — [system#1126](https://github.com/libbitcoin/libbitcoin-system/pull/1126#discussion_r315178344)

**Mark file-scoped functions `static` (not `const`) for non-ref returns.**
> There's no need for `const` as ownership of the result is retained by the caller. ... since this is a file-scoped function it should be predicated with `static`. — [system#947](https://github.com/libbitcoin/libbitcoin-system/pull/947#discussion_r187419018)

---

## Formatting & whitespace

**Don't wrap lines in test cases** (use intermediate vars; the 80-char rule is relaxed in tests). Multi-line braced *initializers* are fine — the rule targets wrapped statements.
> Avoid wrapping lines in test cases (relaxed requirement vs. non-test code). The validity of the test can only be verified visually, so it must be a simple series of declarations. — [system#947](https://github.com/libbitcoin/libbitcoin-system/pull/947#discussion_r187434146)
> Avoid line wrapping in test cases. 80 char rule doesn't apply. Use intermediate vars to reduce length as desired. — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#discussion_r3383607146)
> This is fine as an initializer, not a wrap. — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#discussion_r3385598004)

**Declare test vectors as file-scope `constexpr`, computed at compile time** (libbitcoin has constexpr base16/hash utils); don't convert both sides of an assertion at runtime, and don't reach for `uint256_t`.
> This test expectation can just be declared as a file scope constexpr `hash_digest` derived from the literal string. And the string can then be derived as constexpr from the hash, all computed once at compile time using our constexpr utils. Shouldn't have to resort to converting both sides of a test case very often, and don't generally need uint256_t. — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#discussion_r3385571262)

**Leave a blank line after a closing scope** (and scopes/comments are *preceded* by blank lines).
> The } without a trailing ; (or continuation such as "catch") closes a scope. This should be followed with a blank line as a matter of style. — [system#406](https://github.com/libbitcoin/libbitcoin-system/pull/406#discussion_r67959435)
> ... I applied two commonly applied rules: scopes and comments are preceded by blank lines. — [system#407](https://github.com/libbitcoin/libbitcoin-system/pull/407#discussion_r67963885)

**Put a space after `for`/`if`/`while`/`switch`** (they are not functions).
> Style: should be a space in `for(` since `for` (and `if` below) is not a function/method. — [system#367](https://github.com/libbitcoin/libbitcoin-system/pull/367#discussion_r53571577)
> Style: space after `if` (it's not a function). — [system#1139](https://github.com/libbitcoin/libbitcoin-system/pull/1139#discussion_r323687519)

**Use balanced braces.**
> Style: use balanced braces. — [system#367](https://github.com/libbitcoin/libbitcoin-system/pull/367#discussion_r53571582)
> Style: balance braces. — [system#1713](https://github.com/libbitcoin/libbitcoin-system/pull/1713#discussion_r2270217289)

**No braces on single-line scopes.**
> No braces on simple single line scopes (`for` and `if` in this case). — [system#631](https://github.com/libbitcoin/libbitcoin-system/pull/631#discussion_r92954031)
> Braces should not be used for single line scope. — [database#268](https://github.com/libbitcoin/libbitcoin-database/pull/268#discussion_r257411404)

**Avoid floating/vertical alignment — it doesn't refactor well.**
> Style: avoid floating alignments, they don't refactor well. — [system#367](https://github.com/libbitcoin/libbitcoin-system/pull/367#discussion_r53571536)
> Style: line wrap should be simple indented not aligned with (. — [database#243](https://github.com/libbitcoin/libbitcoin-database/pull/243#discussion_r243060113)

**Use 4-space indentation (never tabs).**
> Style: use 4 spaces per indent (vs. tabs). — [network#61](https://github.com/libbitcoin/libbitcoin-network/pull/61#discussion_r82546631)

**Put a space after commas.**
> Style: space after `,`. — [system#1139](https://github.com/libbitcoin/libbitcoin-system/pull/1139#discussion_r323687137)

**Add whitespace inside braced initializers** — `{ value }`.
> Style: whitespace on braces: `keys.insert({ public_key, secret });`. — [system#947](https://github.com/libbitcoin/libbitcoin-system/pull/947#discussion_r187416740)

**Don't wrap parameter lists until you hit the 80-char limit** (non-test code).
> Style: don't wrap parameters until hit 80 char limit. — [system#947](https://github.com/libbitcoin/libbitcoin-system/pull/947#discussion_r187429533)

**No trailing comments.**
> Style: no trailing comments. — [system#1033](https://github.com/libbitcoin/libbitcoin-system/pull/1033#discussion_r216493838)

**Leave a blank line after the primary own-header include.**
> Style: blank line after primary own header include. — [system#1713](https://github.com/libbitcoin/libbitcoin-system/pull/1713#discussion_r2277739185)

**Brace conditionally-executed/multiline macros** (the one exception to single-line-no-braces).
> Conditionally-executed macros should be braced as they may have multiple lines, resulting in insidious bugs. — [network#193](https://github.com/libbitcoin/libbitcoin-network/pull/193#discussion_r171761140)

---

## Includes, headers & code structure

**Don't pollute the namespace — scope types/functions to a class, or keep them in the `.cpp`.**
> Scope to class or use only in cpp. Don't want to proliferate ad-hoc types in the namespace. — [system#406](https://github.com/libbitcoin/libbitcoin-system/pull/406#discussion_r67960526)
> Avoid global (database::) namespace pollution. This should be a member of `query`. — [database#804](https://github.com/libbitcoin/libbitcoin-database/pull/804#discussion_r3350942408)

**Prefer a private `static` method to a file-scope function** (testable, better organized).
> Prefer private static method to file scope function. This facilitates testing of the method ... and more strongly organizes code. — [system#406](https://github.com/libbitcoin/libbitcoin-system/pull/406#discussion_r67945336)

**Don't make a global/`bc` typedef — qualify fully in the header, alias locally in the `.cpp`.**
> Avoid making this a global bc typedef. ... preferably just use the fully qualified name in the header and use a local typedef in the cpp file. — [system#406](https://github.com/libbitcoin/libbitcoin-system/pull/406#discussion_r67944916)
> Style: replace repeating lengthy namespace qualifiers with `using`. — [system#1022](https://github.com/libbitcoin/libbitcoin-system/pull/1022#discussion_r213427937)

**Never declare `using namespace` in a header.**
> Avoid declaring `using namespace` in headers. — [server#493](https://github.com/libbitcoin/libbitcoin-server/pull/493#discussion_r226293723)
> All of these should be removed from inside of the `libbitcoin::explorer` namespace: `using namespace bc; using namespace bc::explorer;` — [explorer#416](https://github.com/libbitcoin/libbitcoin-explorer/pull/416#discussion_r90543690)

**Don't repeat the namespace in a symbol's name.**
> The symbol name `electrum_v1_dictionary` includes the namespace "electrum", which is redundant. — [system#846](https://github.com/libbitcoin/libbitcoin-system/pull/846#discussion_r154855327)
> The word `random` in each function name is a redundancy that should be removed. — [system#913](https://github.com/libbitcoin/libbitcoin-system/pull/913#discussion_r172363273)

**Remember an `.ipp` is a header — it pollutes scope too.**
> Avoid global (in this case `database::`) namespace pollution. These are insidious, so just be cognizant that an IPP is a header. — [database#804](https://github.com/libbitcoin/libbitcoin-database/pull/804#discussion_r3350906932)

**Include the headers you use directly.**
> `#include <memory>` — [system#406](https://github.com/libbitcoin/libbitcoin-system/pull/406#discussion_r67944899)
> Should `#include <functional>`. — [client#229](https://github.com/libbitcoin/libbitcoin-client/pull/229#discussion_r209470537)

**Keep third-party headers out of public headers — include them only in `.cpp`.**
> The libbitcoin developer does not need the zeromq headers when linking ... Those libs only include zeromq in their cpp files. I accomplished this by redefining one ... of the zeromq structures in one of our headers. — [server#449](https://github.com/libbitcoin/libbitcoin-server/pull/449#discussion_r195212776)

**Nest namespaces rather than flattening them into names.**
> `bc::explorer::commands` should be implemented as a third nested namespace. — [explorer#416](https://github.com/libbitcoin/libbitcoin-explorer/pull/416#discussion_r90544072)

**Delete dead/vestigial declarations and obsolete headers.**
> This line of code should be removed ... There is no implementation for it. It's vestigial dead code. — [system#1625](https://github.com/libbitcoin/libbitcoin-system/issues/1625#issuecomment-2768048401)
> `stream.hpp` should be deleted, and build regenerated (for msvc). — [client#234](https://github.com/libbitcoin/libbitcoin-client/pull/234#issuecomment-419682109)

**Avoid build-warning-heavy machinery like `BC_DEPRECATED`.**
> Note also that we don't use `BC_DEPRECATED` because it creates heavy build warnings. — [system#913](https://github.com/libbitcoin/libbitcoin-system/pull/913#discussion_r172458618)

---

## Tests

**Test naming: `class|file__method|function__condition__expected_result` (four-part).**
> Use four part test naming ...: `BOOST_AUTO_TEST_CASE(qrcode__invoke__size_one__success)` — [explorer#314](https://github.com/libbitcoin/libbitcoin-explorer/pull/314#discussion_r50646914)
> With overloaded methods use the second test name term to differentiate, such as: `transaction_database__store2__multiple_transactions__success` — [database#233](https://github.com/libbitcoin/libbitcoin-database/pull/233#discussion_r228614934)

**Keep tests small — one behavior per test.**
> One giant test case is not ideal. Each individual function/method should be tested independently for each of its conditions. That allows us to see exactly what is broken when a test fails. — [system#947](https://github.com/libbitcoin/libbitcoin-system/pull/947#discussion_r187434285)

**Make tests fully declarative — no internal loops or conditions** (except looping external text vectors).
> Test cases should be fully declarative, without internal loops or conditions. There are a few exceptions in libbitcoin, some for historical reasons. — [system#947](https://github.com/libbitcoin/libbitcoin-system/pull/947#discussion_r187434285)
> Avoid conditions (including loops) in test cases that are not strictly looping over external text vectors (data-driven). — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#discussion_r3383612549)
> Don't use dynamically-defined test vectors. — [system#947](https://github.com/libbitcoin/libbitcoin-system/pull/947#discussion_r187432199)

**Know the test taxonomy — Unit / Component / Functional / Acceptance.**
> * Unit Test - smallest unit possible/practical ... * Component Test - aggregate of units ... * Functional Test - system function (e.g. endpoint communication over a socket, public API). * Acceptance Test - performed over the compiled executable. — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#issuecomment-4662487645)
> ... what we call component (large unit aggregates) test as opposed to unit test ... we try to limit this to validation against public vectors but also test each unit individually. — [system#1856](https://github.com/libbitcoin/libbitcoin-system/pull/1856#discussion_r3336023499)

**Add unit-test coverage for every new class; remove stale coverage exclusions.**
> Please add unit test coverage for the new classes. — [system#969](https://github.com/libbitcoin/libbitcoin-system/pull/969#issuecomment-396084230)

**Make internals testable — expose as `protected` class statics rather than burying them.**
> These can all become protected class static. No change in performance ... but allows for unit testing. This becomes especially important in template helpers (i.e. in hpp/ipp). — [system#1856](https://github.com/libbitcoin/libbitcoin-system/pull/1856#discussion_r3350449133)

**Promote demos/ad-hoc programs into real unit tests (or delete).**
> Please change `normalization_demo.cpp` into unit tests (or just delete if redundant). — [system#1791](https://github.com/libbitcoin/libbitcoin-system/pull/1791#discussion_r2919919492)

**Assert error/failure cases — don't suppress them.**
> Don't suppress error cases: `BOOST_REQUIRE(ec_negate(...))` — [system#947](https://github.com/libbitcoin/libbitcoin-system/pull/947#discussion_r187435796)

**Use typed numeric literals in test macros** (avoid cross-compile errors).
> With test macros use typed numeric literals to avoid cross-compile errors (vc++?). `BOOST_REQUIRE_EQUAL(outgoing_headers->size(), 1u);` — [database#251](https://github.com/libbitcoin/libbitcoin-database/pull/251#discussion_r244871208)

**Group assertions into blocks** — terminate a section with `BOOST_REQUIRE(...)` then a blank line.
> I tend to group the statements such that `BOOST_REQUIRE(...)` ... terminates the section, leaving a blank line after, then on to the next group. — [system#1118](https://github.com/libbitcoin/libbitcoin-system/pull/1118#discussion_r307573685)

**Treat test utilities as source** — they must be tested and follow source style (80 char).
> Test utilities are considered source not considered tests, which means they should be tested and conform to source style (80 char). — [database#251](https://github.com/libbitcoin/libbitcoin-database/pull/251#discussion_r244869438)

**Use streams instead of files, and centrally-declared constants, to keep tests isolated.**
> By using stream in place of file you avoid hitting the file system for tests (and the need to deconflict file paths/names). — [explorer#314](https://github.com/libbitcoin/libbitcoin-explorer/pull/314#discussion_r50646969)

**When a test must iterate a small fixed set (offsets × sizes), use `std::for_each` over const iterators, not range-for; no explanatory comment above the test case.**
He rewrote our merged tests this way (system#2043, b1fea7524): `std::for_each(offsets.cbegin(), offsets.cend(), [&](size_t offset) { ... });`, nested for sizes. He also deleted our one-line `// Caller buffers are not word aligned ...` comment above each `BOOST_AUTO_TEST_CASE`, because the test name already says it.
> tests: unaligned CTR (native and vector against sliced, offsets {1, 5, 16, 32, 48} at every test size, including in place, with the counters checked), and AES-128-GCM encrypt and decrypt at the same offsets. The loops are `std::for_each` over const iterators. — [system#2043](https://github.com/libbitcoin/libbitcoin-system/pull/2043#issuecomment-5933392638)

**From the Slack archive (verified 2026-10-23, the libbitcoin Slack archive):**
- Taxonomy he uses: Unit, Component, Functional, Acceptance ([2026-06](https://libbitcoin.info/slack/2026/06/#p1781027525528809)). Name which one a new test is.
- *"Our CI bar has long been set to 80%, which is the level where unit testing provides a material code quality benefit."* It is the release gate on every repo ([2026-09](https://libbitcoin.info/slack/2026/09/#p1788905051807139)). Tests that raise coverage of system's chain/machine code are welcome on their own merit.
- Vector suites are not enough: two interpreter regressions were *"not caught by the full set of bitcoind script tests, which is a strong argument for the value of actual unit testing"* ([2023-04](https://libbitcoin.info/slack/2023/04/#p1680348154491199)).
- Passing tests can hide unreached code: *"tests were all passing, but this code wasn't being reached"* ([2025-01](https://libbitcoin.info/slack/2025/01/#p1738030738837789)). Prove each new test reaches the change: revert it and watch the test fail.
- Benchmarks: *"an ideal test is to hit the live network"* ([2024-04](https://libbitcoin.info/slack/2024/04/#p1713035970763129)). Control for OS memory-map caching between runs, which made a confirm run *"5-10x faster"* ([2023-04](https://libbitcoin.info/slack/2023/04/#p1681687405883529)). Match bandwidth before comparing with bitcoind: bs is network limited ([2025-09](https://libbitcoin.info/slack/2025/09/#p1757638489994669)).
- *"Until you identify a problem, there is no problem to solve."* ([2021-05](https://libbitcoin.info/slack/2021/05/#p1620759909416200)) Measure before proposing an optimization.

**No conditional helpers, no macro sandwich, helpers obey line length (system#2106, 2026-10-22).**
> This is a pattern we avoid. The test has become conditional and simply exported to a helper to bypass the no test conditions rule. — [system#2106](https://github.com/libbitcoin/libbitcoin-system/pull/2106)
> Don't sandwich macros (style). — [system#2106](https://github.com/libbitcoin/libbitcoin-system/pull/2106) (also "style (macro sammich)", database#804)
> line length (this isn't a test) — [system#2106](https://github.com/libbitcoin/libbitcoin-system/pull/2106), on a static helper in a test file
Check before pushing: `python3 tools/lb_stylecheck.py <repo> <base>` flags helper lines over 80 columns, sandwiched macros and conditionals in added test lines.

**Make tests NDEBUG-conditional when behavior depends on assertions optimized out in release.**
> In this case you must make the test ndebug conditional. ... we don't want the cost of the runtime checks in ndebug builds. — [database#243](https://github.com/libbitcoin/libbitcoin-database/pull/243#issuecomment-447690184)

---

## Other recurring conventions (C++ idioms, design & PR process)

**Simplify boolean returns; avoid the `if (x) return true; else return false` idiom.**
> prefer simpler: return !ec; — [system#406](https://github.com/libbitcoin/libbitcoin-system/pull/406#discussion_r67945459)
> I generally try to avoid this idiom except in the simple case of a single condition. — [system#1117](https://github.com/libbitcoin/libbitcoin-system/pull/1117#discussion_r307575439)

**Follow the published Style Guide: 80-char lines, hpp format (private after public), name every magic number, lower-case hex literals.**
> Style: private after public: https://github.com/libbitcoin/libbitcoin/wiki/Style-Guide#hpp-format — [system#965](https://github.com/libbitcoin/libbitcoin-system/pull/965#discussion_r193448206)
> Yes, IAW style guide, give each magic number a name. — [system#1118](https://github.com/libbitcoin/libbitcoin-system/pull/1118#discussion_r305557151)
> style: generally we lower case literal hex encoding. — [system#1791](https://github.com/libbitcoin/libbitcoin-system/pull/1791#discussion_r2919946847)

**Avoid unnecessary copies and allocations; reuse type aliases and the byte-stream/endian writers.**
> Assignment here creates an unnecessary copy. Compiler might optimize, but I wouldn't count on it. — [system#1118](https://github.com/libbitcoin/libbitcoin-system/pull/1118#discussion_r307570487)
> We end up with lots of allocations like this in deserialization ... Memory matters, so we use this technique as a standard pattern. — [client#188](https://github.com/libbitcoin/libbitcoin-client/pull/188#issuecomment-340703321)

**Use system math/helper functions instead of raw operators** (`is_zero()`, `add1()`, `to_half()`, `floored_subtract()`, get/set-bit); avoid raw bitwise tricks. The store is **highly concurrent** — never assume `top > height`; clamp subtractions.
> style: use `!is_zero()`. — [system#1791](https://github.com/libbitcoin/libbitcoin-system/pull/1791#discussion_r2920030640)
> bitwise operations should use system/math functions ... done explicitly using get/set bit functions. — [system#1791](https://github.com/libbitcoin/libbitcoin-system/pull/1791#discussion_r2919996201)
> use `add1(height)` ... Use `to_half(times.size())` — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#discussion_r3385537894)
> Also top is not assured to be greater then height here (store is highly concurrent). Always be wary of math, but especially subtraction. Use `system::floored_subtract(top, add1(height))` here. — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#discussion_r3385538870)

**Use the `possible_*_cast` helper family, never raw `static_cast`; use system literal suffixes (`1_ni64` or `-(1_i64)`) for negated literals.**
> Shouldn't cast from `size_t` to `uint64_t` (there is one case where this is required, assigning size_t to our rpc variant has a problem on xcode due to size_t definition). If it was necessary you would use `possible_wide_cast<uint64_t>(height)`. — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#discussion_r3385538581)
> `? possible_sign_cast<int64_t>(top - add1(height)) : 1_ni64;` Negated literals are a little awkward, this also works: `-(1_i64)`. — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#discussion_r3385538870)

**Don't recompute stored or process-constant values** — MTP is stored in each header's context field; process-lifetime constants get a local `static`.
> Should not compute MTP in this manner, it's stored in the context field for every header and can be obtained by single direct query. — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#discussion_r3385537654)
> This is a constant for the life of the process, don't recompute. A local static would be fine (compute once on first use, minor access cost after). ... This likely recomputes a full block serialization and hash computation on each call. — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#discussion_r3385557485)

**Reach for system string/util functions before hand-rolling** (`starts_with`, `trim_right`); use `return {};` and value-init loop counters (`for (size_t index{}; ...)`).
> Use `system::starts_with(...)`. — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#discussion_r3385577215)
> Can use `system::trim_right(...)` for this. — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#discussion_r3385597353)

**`shared_ptr` truthiness: the bool operator is sufficient; `is_null()` is for raw pointers.**
> For shared_ptr the bool operator is sufficient, but up to you. `is_null()` only required for raw pointer checks. — [server#795](https://github.com/libbitcoin/libbitcoin-server/pull/795#discussion_r3385594843)

**Don't accept config values derivable from other values; truth in one place; logic out of settings.**
> The idea is that we should not ask someone to provide a config value that is redundant with other config values. If it can be derived it should be. — [node#373](https://github.com/libbitcoin/libbitcoin-node/pull/373#discussion_r212802181)
> Logic should be kept out of the settings classes. — [system#1004](https://github.com/libbitcoin/libbitcoin-system/pull/1004#discussion_r209465331)
> We don't do this even for the candidate and confirmed top heights. truth in once place. — [database#804](https://github.com/libbitcoin/libbitcoin-database/pull/804#discussion_r3336264797)

**Eliminate redundant parameters: if an object is already passed, don't also pass what it exposes.**
> Node exposes settings so passing settings is redundant. — [node#356](https://github.com/libbitcoin/libbitcoin-node/pull/356#discussion_r197625772)
> The `retarget` parameter is redundant with the `settings` parameter. — [system#1004](https://github.com/libbitcoin/libbitcoin-system/pull/1004#discussion_r209465758)

**Order parameters by convention: out-parameters to the left, handlers last.**
> Out parameters should be to the left of the parameter list. — [system#1143](https://github.com/libbitcoin/libbitcoin-system/pull/1143#discussion_r347339361)
> By convention handlers should be the last parameter. — [server#457](https://github.com/libbitcoin/libbitcoin-server/pull/457#discussion_r197450695)

**Don't expose internals or writable members; keep things private; avoid abstraction leaks.**
> This should be private. — [system#913](https://github.com/libbitcoin/libbitcoin-system/pull/913#discussion_r172453276)
> The reason we want to avoid updating writable members is that it breaks the caching of derived property values. ... Instead we prefer setters that cause cache invalidation to be handled. — [database#233](https://github.com/libbitcoin/libbitcoin-database/pull/233#discussion_r229842839)

**Avoid exceptions and `try`/`catch`; handle errors with codes/deserializers; never abandon error handling.**
> I never like to see try/catch. This should use `system::deserialize(...)`. — [server#502](https://github.com/libbitcoin/libbitcoin-server/pull/502#discussion_r244650027)
> I disagree entirely with the idea of abandoning error handling at higher level code. ... There is no place in the entire libbitcoin codebase that avoids error handling. — [system#668](https://github.com/libbitcoin/libbitcoin-system/pull/668#issuecomment-274155269)

**Don't initialize an out/return value when there is an independent failure result; leave out-values untouched on failure.**
> In general, no need to initialize returns when there is an independent failure result (return bool). ... truth in one place. — [system#1856](https://github.com/libbitcoin/libbitcoin-system/pull/1856#discussion_r3335700591)
> As an API rule I would avoid changing out values unless the call succeeds. — [system#156](https://github.com/libbitcoin/libbitcoin-system/pull/156#issuecomment-66010590)

**Avoid unsafe/anachronistic C functions (`memcmp`, `wcscmp`, `strtoul`).**
> Avoid unsafe (and anachronistic) string functions (wcscmp). — [system#1235](https://github.com/libbitcoin/libbitcoin-system/pull/1235#discussion_r723662728)
> Avoid memcmp as it can be unsafe depending on circumstance. It's better to use std::equal where possible. — [system#846](https://github.com/libbitcoin/libbitcoin-system/pull/846#discussion_r155277051)

**Replace conditionality with independent handlers/overloads or a sentinel value.**
> Avoid the conditionality here, create independent handlers. — [server#502](https://github.com/libbitcoin/libbitcoin-server/pull/502#discussion_r244545057)
> The zero limit should be implemented a sentinel for unlimited so that this is not required. — [server#514](https://github.com/libbitcoin/libbitcoin-server/pull/514#discussion_r258742721)

**Don't reference specific coins; express each behavior change as an independent fork flag.**
> Don't refer to specific coins, indicate each independent behavior change with an independent flag, e.g.: `[fork] retarget_overflow_patch = false` ... and pass through code in this manner. — [system#1015](https://github.com/libbitcoin/libbitcoin-system/pull/1015#discussion_r211871773)

**Prize readability; no hacks/trickery that need a pile of comments.**
> We don't use these sort of hacks in libbitcoin. A key objective is readability. If it takes a pile of comments to explain trickery, it's a problem. — [system#1139](https://github.com/libbitcoin/libbitcoin-system/pull/1139#discussion_r323729710)

**Invert conditions to return early and reduce nesting depth.**
> For style I would invert this and return, reducing depth. — [network#242](https://github.com/libbitcoin/libbitcoin-network/pull/242#discussion_r321958974)

**Prefer composition over overloading commands/functions.**
> We prefer to use composition vs. overloading. — [explorer#553](https://github.com/libbitcoin/libbitcoin-explorer/issues/553#issuecomment-380604024)

**Keep lower-level libraries thin where they belong; push computation over data out to the caller.**
> Explorer is intended as a thin shell around other libraries. We do not want to introduce material functionality in explorer. — [explorer#314](https://github.com/libbitcoin/libbitcoin-explorer/pull/314#discussion_r50646323)
> We want the server to provide the indexed data in convenient formats, but to push subsequent computation over that data to the caller. — [server#754](https://github.com/libbitcoin/libbitcoin-server/pull/754#issuecomment-4446875024)

**Vector casts require vector-aligned storage; unaligned memory goes through byte-pointer `f::load`/`f::store`.**
GCC derives alignment from the cast's type (`std::array<__m128i, N>&`) and emits aligned moves even when the access uses `_mm*_loadu`/`_mm*_storeu`. Never form a vector reference to caller memory. Load and store it through the byte-pointer helpers he added in system#2043: `f::load<xWord>(const uint8_t*)` and `f::store(uint8_t*, xWord)`, for Intel 128/256/512, NEON and none. A byte-loop workaround is correct but costs throughput; he replaced ours.
> adds `f::load<xWord>(const uint8_t*)` and `f::store(uint8_t*, xWord)` for Intel 128/256/512, NEON 128, and the no-intrinsics stub. They call the unaligned intrinsics on byte pointers. No vector reference is formed, so no compiler can infer alignment — [system#2043](https://github.com/libbitcoin/libbitcoin-system/pull/2043#issuecomment-5933392638)
> They said vector casts were safe when accessed through unaligned intrinsic load/store, which is wrong, as shown above. — [system#2043](https://github.com/libbitcoin/libbitcoin-system/pull/2043#issuecomment-5933392638) (on the old `array_cast.hpp` notes, rewritten in f9e3c5d30)
Use "vector aligned", not "word aligned", for this.

**Don't invoke a caller-provided handler under a lock; keep critical sections small.**
> A caller-provided handler should not be invoked under a lock unless absolutely necessary. This sets up a deadlock condition ... Critical sections should be kept small enough that all possible code paths under lock can be visually-verified. — [client#252](https://github.com/libbitcoin/libbitcoin-client/pull/252#discussion_r247323348)

### PR / git process
- **AI-generated findings get no benefit of the doubt.** When someone posted a list of Claude-generated improvement ideas, his answer was *"No, surprisingly most of these are bogus. The rest are either not applicable or not significant."* ([2026-05-12](https://libbitcoin.info/slack/2026/05/#p1778591901360889)) Never forward a model-generated finding without a reproduction on current master, and label every claim VERIFIED or UNVERIFIED.
- **A small regression fix is welcome as a PR:** *"PR welcome."* ([2026-07](https://libbitcoin.info/slack/2026/07/#p1784831201936239))
- **CI dependency resolution (pmienk, [2026-09-19](https://libbitcoin.info/slack/2026/09/#p1789836006435209)):** each dependency is checked out from `<owner>/<dep>/<same branch name>` if it exists, else `libbitcoin/<dep>/master`. Give every PR in a cross-repo stack the same branch name, and fork CI builds the whole stack. Stale fork masters don't matter.
- **Weekly maintainer meeting:** Wednesdays 9:00 PST ([2026-09-07](https://libbitcoin.info/slack/2026/09/#p1788795304732439)). Discussion stays public in Slack and GitHub.
**One focused, non-breaking PR; squash commits; short descriptive titles.**
> Please collapse these two pull requests into a single commit and a single pull request. — [system#1033](https://github.com/libbitcoin/libbitcoin-system/pull/1033#issuecomment-420080905)
> Please keep commit and PR titles short (and descriptive). ... Otherwise GitHub will truncate. — [blockchain#191](https://github.com/libbitcoin/libbitcoin-blockchain/pull/191#issuecomment-244820866)
> Style: Try to keep PR titles to one line (reign in your clanker). — [network#862](https://github.com/libbitcoin/libbitcoin-network/issues/862#issuecomment-5401293847) (2026-08-25, on an **issue** — the rule is not limited to PRs, and he reads long generated-looking prose as a tell)
> You should create an independent PR ... the PR shouldn't have an internal merge commit. Create an independent pull request by requesting from a distinct local git branch. — [node#383](https://github.com/libbitcoin/libbitcoin-node/issues/383#issuecomment-433571371)

**Attribute a defect to its cause, not to the change that revealed it; and treat duplicate types as the defect.**
> The fix isn't "register node's type" but "delete it". Somehow I got parallel block types in node and network as a result of the `block_view` work. The problem wasn't the `Write bip324 messages natively` commit, but the duplicate types that it exposed. ... That was a stale type that should have been deleted, with the correct behavior in network. The correct fix at that time, as now, is to delete the node types. — [network#862](https://github.com/libbitcoin/libbitcoin-network/issues/862#issuecomment-5401366847) (2026-08-25)

**Explain *how* and *why* a change fixes a problem; observed behavior isn't enough.**
> When making a change like this please explain *how* the change is resolving a problem. Observation of shutdown behavior is insufficient. — [blockchain#456](https://github.com/libbitcoin/libbitcoin-blockchain/pull/456#issuecomment-420544059)

**Never hand-edit generated build artifacts — change generated code in libbitcoin-build, and coordinate downstream repos.**
> Changes to generated code should be first made to libbitcoin-build. — [system#1040](https://github.com/libbitcoin/libbitcoin-system/pull/1040#issuecomment-430418494)
> Please make matching changes in bs/bx repos. — [server#1009](https://github.com/libbitcoin/libbitcoin-server/pull/1009#issuecomment-413008984)

---

## Delta vs the official wikis (compared 2026-06-10)

Compared against the canonical [Style-Guide](https://github.com/libbitcoin/libbitcoin/wiki/Style-Guide) and [Test-Guide](https://github.com/libbitcoin/libbitcoin/wiki/Test-Guide) wikis. **No genuine conflicts found** — this mined guide is the *case law* to the wiki's *constitution*. Where both cover a topic they agree (no-`const`-by-value, blank line before comments / after closing scope, space after keywords, avoid abbreviations/acronyms, Hungarian, `using` in headers, raw pointers, `long`, exceptions, magic numbers, one-class-per-file, out_-params-left, declarative four-part-named unwrapped tests).

**In the official wikis but NOT mined from reviews — read the wiki for these:**
- **File skeletons** (HPP/CPP/IPP/H/C): license header, include ordering (system → other libs → bitcoin libs, each sorted), public-before-private class layout, `#endif` guard naming.
- **Comment-symbol taxonomy:** `///` = public API doc, `//` = commentary, `////` = temporarily disabled code.
- **Case conventions:** everything lowercase except `DEFINE`/macros UPPER and template type params PascalCase; private members suffixed `_`; `_` not `-` in filenames.
- **Integer discipline:** fixed-width `<cstdint>` types, `size_t` for arbitrary length, no implicit narrowing (guarded `static_cast` only), **test subtraction for underflow / addition for overflow before the operation**, `sizeof(void*) ≠ sizeof(size_t)`.
- **Misc:** functions never defined in headers unless template/inline/constexpr; flow control on new lines; one logical line per line; spaces around operators; >3 nesting levels = reorganize ("flat over nested, dumb over clever, slow+clear over fast+obtuse"); no globals/`goto`; don't tolerate warnings; guard public-API params (assertions are not guards, debug-only); `char` is UTF-8 everywhere; function names read like a sentence.
- **Test-Guide extras:** use the *least general* BOOST helper (`BOOST_REQUIRE(!x)` not `REQUIRE_EQUAL(x, false)`; `REQUIRE_EQUAL` for serializable values); **condition under test on the left, expectation on the right**; test `constexpr` with `static_assert`; fixtures for setup/teardown; overload tests numbered `construct1`/`construct2`; test files mirror source file names.

**In this mined guide but NOT in any wiki — unknowable without review history:**
- The entire **terminology layer**: never "Core" (→ Satoshi/bitcoind), never scriptPubKey/scriptSig/segwit (→ output script / input script / witness), p2sh → "embedded", `// TODO:` for deferred work. (The rules that bit system#1874.)
- The modern-C++ layer the wiki predates: `auto`/`const auto` locals, `const auto&` range-for, `const` on all locals, `shared_ptr` by `const&`, avoid `unique_ptr`, value-init `{}`.
- Micro-formatting: no braces on single-line scopes, no trailing comments, no floating alignment, whitespace in braced initializers, blank line after own-header include, lowercase hex.
- Naming detail: bare-noun getters (no `get_`), property params named `value`, no "type" in type names, no namespace repetition in symbols, altcoin fork-flag prefixes.
- Design philosophy: truth in one place, no derivable config/redundant params, sentinel over conditionality, composition over overloading, thin libraries, handlers last, no handler under a lock, don't touch out-values on failure, system math helpers (`is_zero()`/`add1()`), avoid `memcmp`/`strtoul`/`wcscmp`.
- The whole **PR process** section (squash, short titles, explain why/how, libbitcoin-build first, no merge commits inside a PR).

**One apparent conflict, resolved:** the wiki says "don't treat non-boolean values as boolean," yet his blessed idiom is `return !ec;`. Resolution: the wiki rule targets integers/sizes (use comparisons or `is_zero()`); `error_code`'s bool conversion is an explicitly endorsed exception.

**Note:** the wiki shows its age (`boost::filesystem::path`, pre-`system` include guards) — where it disagrees with current code, current code + this mined guide win; the review quotes here run through 2026.
