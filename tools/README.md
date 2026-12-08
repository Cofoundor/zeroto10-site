# tools — checks for the site-film prototype

Python + Playwright (`pip install playwright`, then `playwright install chromium`).
Run with `PYTHONIOENCODING=utf-8` so the ₹ prints (with `python -I`, which ignores that variable, use `-X utf8` instead).

**Always the real GPU:** every script launches `channel="chromium"` with
`--enable-gpu --ignore-gpu-blocklist`. The default headless shell draws in software and makes
everything look slower than it is.

| Script | What it checks | Good result (7 Dec 2026) |
|---|---|---|
| `phases.py index.html 4` | frame cost per phase of the film (pile, flood, gather, light, box, brain idle) on a phone with the CPU slowed 4x | every phase under ~8% frames over 25 ms |
| `compare.py` | the product's Marketing floor vs the site, 3 interleaved runs | site brain idle ≈ product idle (~5%) |
| `test_mkt2.py` | marketing.html: interrupting answers, no scroll chasing, typed questions, Approve, phone overflow, fly in from the brain and Back (Back is now the bar's Home link, `#back`) | `errors: []`, `flew_to: marketing.html` |
| `test_depts.py` | hiring/pr/sales/ops at 1440×900 and a 390×844 phone (DPR 3): overflow, brain-card label collisions, chips, interrupt, typed questions, Approve, Work tab; the home brain's red thoughts named; fly in from the brain and Back | `errors: []`, everything OK, `fly_*: ok` |
| `make_depts.py` | not a check: writes the sections (from `dept_sections.py`) into marketing.html, then regenerates the four department pages from it | prints five lines |
| `test_dx.py [dept …]` | the sections under each department page (9 Dec), Chromium and WebKit, laptop and phone: the first screen ends at the 48px band, no overflow, the chat answers, every section reveals, the bar sticks, the phone's Talk/Work switch leaves and comes back, the start box opens sign-up without the task in the address, a question opens, the band's link lands on 01 | `ALL OK`, `errors []` |
| `test_interact.py` | home brain: hover Hiring, drag a dot and it springs home, the box | `errors: []` |
| `test_stuck.py` | a dragged dot never sticks to the cursor | `after_blur_ox` near 0 |
| `sections_scroll.py [page] 4` | the sections under the film (or `about.html`): a steady scroll down and up, and tapping through the five departments, on a phone with the CPU slowed 4x | jank% in single digits, `errors: []` |

Jank numbers move a few points between runs (the machine's other work). Run twice before
believing a change.
