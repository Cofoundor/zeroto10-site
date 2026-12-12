"""Product vs site, interleaved 3x under the same conditions (phone, real GPU, CPU 4x applied after load).
Reports the median jank% (frames over 25 ms) per scenario."""
import pathlib, json, statistics as st
from playwright.sync_api import sync_playwright
FILM = (pathlib.Path(__file__).resolve().parent.parent / "index.html").as_uri()  # this checkout, not main
PROD = "https://delightful-bush-07e5e5c00.7.azurestaticapps.net/marketing"
INIT = """window.__ft = []; let __last = 0;
(function tick(t){ if (__last) window.__ft.push(t - __last); __last = t; requestAnimationFrame(tick); })(0);"""
def jank(pg):
    ft = [x for x in pg.evaluate("window.__ft") if x > 0]
    return round(100 * sum(1 for x in ft if x > 25) / max(1, len(ft)), 1)
res = {}
def put(k, v): res.setdefault(k, []).append(v)
with sync_playwright() as pw:
    b = pw.chromium.launch(channel="chromium", args=["--enable-gpu", "--ignore-gpu-blocklist"])
    def page():
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.add_init_script(INIT); return ctx, pg, ctx.new_cdp_session(pg)
    for rnd in range(3):
        ctx, pg, cdp = page()
        pg.goto(PROD, wait_until="networkidle", timeout=120000); pg.wait_for_timeout(4000)
        cdp.send("Emulation.setCPUThrottlingRate", {"rate": 4}); pg.wait_for_timeout(500)
        pg.evaluate("window.__ft = []"); pg.wait_for_timeout(4000); put("product idle", jank(pg))
        box = pg.locator("textarea, input[type=text]").first
        pg.evaluate("window.__ft = []")
        try:
            box.tap(); box.fill("What should we post this week?"); pg.keyboard.press("Enter"); pg.wait_for_timeout(5000); put("product chat", jank(pg))
        except Exception as e: put("product chat", None)
        ctx.close()
        ctx, pg, cdp = page()
        pg.goto(FILM); pg.wait_for_function("document.fonts.status === 'loaded' && !!window.__film"); pg.wait_for_timeout(2500)
        cdp.send("Emulation.setCPUThrottlingRate", {"rate": 4}); pg.wait_for_timeout(500)
        pg.evaluate("window.__ft = []"); pg.wait_for_timeout(3000); put("site pile", jank(pg))
        pg.evaluate("window.__ft = []")
        for _ in range(55): pg.mouse.wheel(0, 260); pg.wait_for_timeout(110)
        pg.wait_for_timeout(800); put("site scroll whole film", jank(pg))
        pg.evaluate("scrollTo(0, document.getElementById('film').offsetTop + document.getElementById('film').offsetHeight - innerHeight * 1.6)"); pg.wait_for_timeout(2500)
        pg.evaluate("window.__ft = []"); pg.wait_for_timeout(4000); put("site brain idle", jank(pg))
        ctx.close()
    b.close()
print(json.dumps({k: {"runs": v, "median": st.median([x for x in v if x is not None]) if any(x is not None for x in v) else None} for k, v in res.items()}, indent=1))
