#!/usr/bin/env python3
"""Mine every evoskuil comment across the libbitcoin org -> CSV database.
Token comes from env GH_TOKEN (never logged). Two bulk endpoints per repo:
  /pulls/comments  = inline review comments (where line-level style notes live)
  /issues/comments = issue + PR-conversation comments
Writes raw + style-flagged CSVs incrementally (crash-safe)."""
import os, json, csv, time, sys, urllib.request, urllib.error

TOKEN = os.environ["GH_TOKEN"]
AUTHOR = "evoskuil"
HDRS = {"User-Agent": "voskuil-notes", "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/vnd.github+json"}
# core C++ repos first (highest signal), then build/docs, then forks/bindings
REPOS = ["libbitcoin-system","libbitcoin-server","libbitcoin-network","libbitcoin-node",
         "libbitcoin-database","libbitcoin-blockchain","libbitcoin-consensus",
         "libbitcoin-protocol","libbitcoin-client","libbitcoin-explorer","libbitcoin-build",
         "libbitcoin.github.io","electrum","secp256k1","python-libbitcoin","libbitcoin-c","pylibbitcoin"]

RAW = "data/voskuil_notes_raw.csv"
STYLE = "data/voskuil_notes_style.csv"
LOG = "voskuil_fetch.log"

# coarse pre-filter for corrective / directive language (synthesis pass refines)
KW = ["avoid","instead","we use","we don't","we do not","we consistently","we refer","we name",
      "prefer","rename","convention","should be","should not","shouldn't","do not ","don't",
      "misnomer","unnecessary","not necessary","redundant","lowercase","uppercase","const&",
      "const &","by reference","by value","naming","// todo","todo:","whitespace","indent",
      "blank line","trailing","this should","use the","use a ","no need","follow the",
      "not how we","consistent with","this is not how","brace","#include","header","not "
      "necessary","drop the","remove the","please ","style"]

def log(m):
    line = f"[{time.strftime('%H:%M:%S')}] {m}"
    print(line, flush=True)
    with open(LOG, "a") as f: f.write(line + "\n")

def get(url):
    for _ in range(6):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers=HDRS))
            data = json.load(r)
            rem = int(r.headers.get("X-RateLimit-Remaining", "999"))
            if rem < 40:
                wait = max(0, int(r.headers.get("X-RateLimit-Reset", "0")) - time.time()) + 5
                log(f"rate low ({rem}); sleeping {wait:.0f}s"); time.sleep(wait)
            return data
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                wait = max(30, int(e.headers.get("X-RateLimit-Reset", "0")) - time.time()) + 5
                log(f"HTTP {e.code}; sleeping {wait:.0f}s"); time.sleep(wait)
            elif e.code == 404:
                return []
            else:
                log(f"HTTP {e.code} on {url}"); time.sleep(3)
        except Exception as ex:
            log(f"err {ex}"); time.sleep(3)
    return []

def paginate(base):
    out, page = [], 1
    while True:
        sep = "&" if "?" in base else "?"
        d = get(f"{base}{sep}per_page=100&page={page}")
        if not isinstance(d, list) or not d: break
        out.extend(d)
        if len(d) < 100: break
        page += 1
        if page > 200: break
    return out

def flag(body):
    b = (body or "").lower()
    return 1 if any(k in b for k in KW) else 0

def num_from(url):
    # .../issues/123  or  .../pulls/123
    try: return url.rstrip("/").split("/")[-1]
    except Exception: return ""

cols = ["repo","kind","number","created_at","path","line","style_flag","html_url","body"]
raw_f = open(RAW, "w", newline="", encoding="utf-8"); raw_w = csv.writer(raw_f); raw_w.writerow(cols)
sty_f = open(STYLE, "w", newline="", encoding="utf-8"); sty_w = csv.writer(sty_f); sty_w.writerow(cols)
open(LOG, "w").close()
log(f"START — {len(REPOS)} repos, author={AUTHOR}")
total = styc = 0

for repo in REPOS:
    rt = rs = 0
    # inline review comments
    for c in paginate(f"/repos/libbitcoin/{repo}/pulls/comments?sort=created&direction=asc".replace("/repos","https://api.github.com/repos")):
        if (c.get("user") or {}).get("login") != AUTHOR: continue
        fl = flag(c.get("body"))
        row = [repo,"inline_review",num_from(c.get("pull_request_url","")),c.get("created_at",""),
               c.get("path",""),c.get("line") or c.get("original_line") or "",fl,c.get("html_url",""),c.get("body","")]
        raw_w.writerow(row); rt += 1
        if fl: sty_w.writerow(row); rs += 1
    # issue + PR conversation comments
    for c in paginate(f"https://api.github.com/repos/libbitcoin/{repo}/issues/comments?sort=created&direction=asc"):
        if (c.get("user") or {}).get("login") != AUTHOR: continue
        fl = flag(c.get("body"))
        row = [repo,"issue_or_pr_comment",num_from(c.get("issue_url","")),c.get("created_at",""),
               "","",fl,c.get("html_url",""),c.get("body","")]
        raw_w.writerow(row); rt += 1
        if fl: sty_w.writerow(row); rs += 1
    raw_f.flush(); sty_f.flush(); total += rt; styc += rs
    log(f"{repo:<24} {rt:>4} evoskuil comments ({rs} style-flagged)")

raw_f.close(); sty_f.close()
log(f"DONE — {total} total evoskuil comments, {styc} style-flagged. -> {RAW} , {STYLE}")
print("VOSKUIL_FETCH_DONE", flush=True)
