#!/usr/bin/env python3
"""House-style check of added test lines: helper lines > 80 columns, BOOST_/BC_ assert macro sandwiched between code lines,
conditionals (if/?:/loops) anywhere in added test code. Usage: stylecheck.py <repo> <base>"""
import re, subprocess, sys
repo, base = sys.argv[1], sys.argv[2]
# Diff from the branch point, so upstream commits newer than the branch are not counted as added.
base = subprocess.run(["git", "-C", repo, "merge-base", base, "HEAD"], capture_output=True, text=True).stdout.strip() or base
files = subprocess.run(["git", "-C", repo, "diff", "--name-only", base, "--", "test"], capture_output=True, text=True).stdout.split()
added = {}
for f in files:
    d = subprocess.run(["git", "-C", repo, "diff", "-U0", base, "--", f], capture_output=True, text=True).stdout
    ln = 0
    for l in d.split("\n"):
        m = re.match(r"@@ -\d+(?:,\d+)? \+(\d+)", l)
        if m: ln = int(m.group(1)); continue
        if l.startswith("+") and not l.startswith("+++"): added.setdefault(f, set()).add(ln); ln += 1
issues = 0
def stmt_start(L, k):
    # First line of the statement that ends on line k (1-based).
    j = k
    while j > 1 and L[j-2].strip() and not L[j-2].rstrip().endswith((";", "{", "}")): j -= 1
    return j
for f, lines in added.items():
    L = open(f"{repo}/{f}").read().split("\n")
    in_case = False; depth = 0
    for i, s in enumerate(L, 1):
        st = s.strip()
        if st.startswith(("BOOST_AUTO_TEST_CASE", "BOOST_FIXTURE_TEST_CASE", "BC_AUTO_TEST_CASE", "BC_FIXTURE_TEST_CASE")): in_case = True; depth = 0
        depth += s.count("{") - s.count("}")
        if i in lines:
            code = lambda x: x and not x.startswith(("BOOST_", "BC_REQUIRE", "BC_CHECK", "REQUIRE_", "//")) and x not in ("{", "}", "};")
            if not in_case and len(s) > 80 and not re.match(r"(constexpr|static const)\b", st):
                print(f"{f}:{i}: helper line {len(s)} cols"); issues += 1
            # A block of assert statements (each may span lines) with code directly above and below.
            macro = lambda x: x.startswith(("BOOST_REQUIRE", "BOOST_CHECK", "BC_REQUIRE", "BC_CHECK", "REQUIRE_"))
            prev_macro = L[i-2].strip() and not L[i-2].rstrip().endswith(("{", "}")) and macro(L[stmt_start(L, i-1)-1].strip())
            if macro(st) and not prev_macro:
                e = i
                while True:
                    depth_p = L[e-1].count("(") - L[e-1].count(")")
                    while e < len(L) and not (depth_p <= 0 and L[e-1].rstrip().endswith(";")):
                        e += 1; depth_p += L[e-1].count("(") - L[e-1].count(")")
                    if e < len(L) and macro(L[e].strip()): e += 1; continue
                    break
                if code(L[i-2].strip()) and e < len(L) and code(L[e].strip()):
                    print(f"{f}:{i}-{e}: sandwiched macro block"); issues += 1
            if re.search(r"\bif \(|\bfor \(|\bwhile \(|\s\?\s", s):
                print(f"{f}:{i}: conditional: {st[:70]}"); issues += 1
        if in_case and depth <= 0 and st == "}": in_case = False
print(f"{issues} issue(s) in {sum(len(v) for v in added.values())} added test lines")
