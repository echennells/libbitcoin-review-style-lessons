# libbitcoin review style and lessons

Working notes for contributing to libbitcoin (evoskuil's repos).

- `STYLE_GUIDE.md` — evoskuil's review style, mined 2026-06-10 from 4,579 public review and issue comments across 17 libbitcoin repos, with verbatim quotes and links. Apply together with the official [Style-Guide](https://github.com/libbitcoin/libbitcoin/wiki/Style-Guide) and [Test-Guide](https://github.com/libbitcoin/libbitcoin/wiki/Test-Guide) wikis.
- `lessons/` — lessons learned from PRs and reviews, one note per file (house style additions, design principles, forward-path check, fail-fast triage, PR discipline, testing method). Each has a short `**Why**` and `**How to apply**`.
- `data/` — the mined comment database: `voskuil_notes_raw.csv` (all 4,579) and `voskuil_notes_style.csv` (1,298 style-flagged).
- `tools/` — `voskuil_fetch.py` regenerates the database (needs a GitHub token in the environment); `lb_stylecheck.py` is a rough pre-push style check.

Start with `STYLE_GUIDE.md` cheat sheet, then `lessons/libbitcoin_house_style.md`, `lessons/voskuil_design_principles.md`, `lessons/evoskuil_forward_implementation.md` and `lessons/feedback_lessons_gate_mechanism.md`.
