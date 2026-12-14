---
name: feedback-perf-claims-scope
description: "Perf/cost claims in libbitcoin PRs: measure in-place AND out-of-place, aligned AND offset, and say which compiler; evoskuil benchmarks on MSVC+GCC; a 'no cost' from one GCC run was wrong on MSVC (+75%). Also when the fix lives in the primitives layer, adding the missing primitive beats a local workaround"
metadata:
  type: feedback
---

From system#2043 (AES-CTR alignment, merged 10-01 with two of his follow-up commits).

**Why:** our PR body said "AES-NI ~15%, VAES-512 unchanged" from one GCC 14 bench (aligned, in place, 1 MiB). He measured MSVC (stork, Zen 4) and GCC 15 (neidermeyer): our byte loop cost +20% AES-NI in place and **+75% VAES in place on MSVC**. He replaced it with byte-pointer vector load/store helpers at zero cost. The "No new API for one call site" heuristic ([feedback_no_new_api_for_one_callsite](feedback_no_new_api_for_one_callsite.md)) misled me: the gap was in the intrinsics layer (no byte-pointer load/store existed), and he filled it for Intel 128/256/512, NEON and none in one commit.

**How to apply:**
- Before writing a cost line, bench the matrix he cares about: out of place, in place, aligned, offset 1; and name the compiler. If MSVC can't be run, say "GCC only" instead of "unchanged".
- If a fix works around a missing primitive (load/store/select), propose adding the primitive across all intrinsics backends. Mention the workaround's cost.
- If a library doc or comment caused the bug (here array_cast.hpp claiming vector casts were safe through unaligned intrinsics), fix the doc in the same PR ([feedback_complement_check](feedback_complement_check.md)).
- Test style he applied: `std::for_each(c.cbegin(), c.cend(), [&](size_t x){...})` instead of range-for; no explanatory comment above a BOOST_AUTO_TEST_CASE.
