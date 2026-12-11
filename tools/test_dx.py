"""9 Dec: the sections under each department page. For every page, in Chromium and WebKit, at a laptop
and a phone: the first screen is still the app (bar + app + the 48px peek band = the viewport), no
sideways overflow, the chat still answers, the phone's Talk/Work switch leaves the bar once the app
scrolls away and comes back, every section reveals, the start box opens sign-up, no errors.
Screenshots of each section go to preview/dx/<engine>/<dept>-<size>-*.png
usage: python -X utf8 tools/test_dx.py [dept ...]"""
import pathlib, re, json, sys
from playwright.sync_api import sync_playwright
import importlib.util as _iu
_sp = _iu.spec_from_file_location("_serve", pathlib.Path(__file__).resolve().parent / "_serve.py")
_sv = _iu.module_from_spec(_sp); _sp.loader.exec_module(_sv)
ORIGIN = _sv.serve(pathlib.Path(__file__).resolve().parent.parent)

base = pathlib.Path(__file__).resolve().parent.parent  # this checkout, not main
out = base / "preview" / "dx"
DEPTS = sys.argv[1:] or ["marketing", "sales", "hiring", "pr", "ops"]
SIZES = [("desk", dict(viewport={"width": 1440, "height": 900})),
         ("lap", dict(viewport={"width": 1024, "height": 768})),
         ("phone", dict(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True))]
rep, errors = {}, []

with sync_playwright() as pw:
    for eng in ["chromium", "webkit"]:
        br = (pw.chromium.launch(args=["--enable-gpu", "--ignore-gpu-blocklist"]) if eng == "chromium" else pw.webkit.launch())
        for d in DEPTS:
            for tag, opts in SIZES:
                if eng == "webkit" and tag == "lap": continue
                key = f"{eng}/{d}/{tag}"
                o = out / eng; o.mkdir(parents=True, exist_ok=True)
                ctx = br.new_context(**opts); pg = ctx.new_page()
                pg.on("pageerror", lambda e, k=key: errors.append(f"{k}: {e}"))
                pg.on("console", lambda m, k=key: m.type == "error" and errors.append(f"{k}: {m.text}"))
                pg.goto((ORIGIN + "/" + f"{d}.html"))
                pg.wait_for_function("!document.documentElement.classList.contains('wait')"); pg.wait_for_timeout(700)
                r = rep.setdefault(key, {})
                g = pg.evaluate("""() => { const b = document.getElementById('bar').getBoundingClientRect(), a = document.getElementById('app').getBoundingClientRect(),
                    p = document.querySelector('.peek').getBoundingClientRect();
                  return { bar: b.height, app: a.height, peekTop: p.top, peekBottom: p.bottom, vh: innerHeight,
                    overflow: document.documentElement.scrollWidth - innerWidth, page: document.documentElement.scrollHeight,
                    tabs: getComputedStyle(document.querySelector('.tabs')).display }; }""")
                r["geom"] = g
                r["first_screen_ok"] = abs(g["peekBottom"] - g["vh"]) <= 1
                pg.screenshot(path=str(o / f"{d}-{tag}-0-first.png"))
                # the chat still answers
                pg.evaluate("__mkt.ask('overview')"); pg.wait_for_timeout(2600)
                r["chat"] = pg.locator(".ex .lead").last.inner_text()[:50]
                # scroll the page down through every section
                secs = pg.evaluate("[...document.querySelectorAll('.dx section')].map(s => s.id || s.getAttribute('aria-labelledby'))")
                for i, sid in enumerate(secs):
                    pg.evaluate(f"document.querySelectorAll('.dx section')[{i}].scrollIntoView({{block: 'start', behavior: 'instant'}})")
                    pg.wait_for_timeout(900)
                    pg.screenshot(path=str(o / f"{d}-{tag}-{i + 1}-{sid}.png"))
                r["away_when_down"] = pg.evaluate("document.getElementById('bar').classList.contains('away')")
                r["tabs_when_down"] = pg.evaluate("getComputedStyle(document.querySelector('.tabs')).display")
                pg.evaluate("window.scrollTo(0, document.documentElement.scrollHeight)"); pg.wait_for_timeout(1000)
                pg.screenshot(path=str(o / f"{d}-{tag}-9-foot.png"))
                r["unrevealed"] = pg.evaluate("[...document.querySelectorAll('.dx .rv')].filter(e => !e.classList.contains('on')).length")
                r["bar_top_when_down"] = pg.evaluate("document.getElementById('bar').getBoundingClientRect().top")
                # the start box opens sign-up (the address isn't followed here)
                pg.evaluate("window.__go = (k) => { window.__went = k; }")
                pg.fill("#startTask", "Write next week's posts")
                pg.press("#startTask", "Enter"); pg.wait_for_timeout(200)
                r["start_box"] = pg.evaluate("[window.__went, document.getElementById('startNote').textContent]")
                r["task_in_url"] = "posts" in pg.url
                # a question opens
                pg.locator(".dx .faq summary").first.click(); pg.wait_for_timeout(300)
                r["faq_open"] = pg.evaluate("document.querySelector('.dx .faq details').open")
                # back to the top: the switch returns
                pg.evaluate("window.scrollTo(0, 0)"); pg.wait_for_timeout(900)
                r["away_at_top"] = pg.evaluate("document.getElementById('bar').classList.contains('away')")
                r["tabs_at_top"] = pg.evaluate("getComputedStyle(document.querySelector('.tabs')).display")
                # the peek link takes you to the jobs
                pg.locator(".dx .peek").click(); pg.wait_for_timeout(1200)
                r["peek_to_jobs"] = round(pg.evaluate("document.getElementById('jobs').getBoundingClientRect().top"))
                ctx.close()
        br.close()

ok = True
for k, r in rep.items():
    g = r["geom"]
    phone = k.endswith("phone")
    bad = []
    if not r["first_screen_ok"]: bad.append(f"first screen: peek bottom {g['peekBottom']} vs {g['vh']}")
    if g["overflow"] > 0: bad.append(f"overflow {g['overflow']}")
    if r["unrevealed"]: bad.append(f"unrevealed {r['unrevealed']}")
    if r["start_box"][0] != "signup": bad.append(f"start box {r['start_box']}")
    if r["task_in_url"]: bad.append("task in url")
    if not r["faq_open"]: bad.append("faq")
    if abs(r["bar_top_when_down"]) > 0.5: bad.append(f"bar not stuck: {r['bar_top_when_down']}")
    if phone and (g["tabs"] == "none" or r["tabs_when_down"] != "none" or r["tabs_at_top"] == "none"): bad.append(f"tabs {g['tabs']}/{r['tabs_when_down']}/{r['tabs_at_top']}")
    if not (g["bar"] - 2 <= r["peek_to_jobs"] <= g["bar"] + 2): bad.append(f"peek → jobs at {r['peek_to_jobs']}")
    ok &= not bad
    print(f"{k:28s} {'ok ' if not bad else 'BAD'} page {g['page']:5d}px  chat: {r['chat'][:34]!r}  {'; '.join(bad)}")
print("errors", errors[:10])
print("ALL OK" if ok and not errors else "PROBLEMS")
(out / "report.json").write_text(json.dumps(rep, indent=1))
