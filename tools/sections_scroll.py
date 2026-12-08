"""Scrolling the sections under the film (7 Dec 2026): phone viewport, real GPU, CPU slowed 4x.
Scrolls from the one-liner to the footer at a steady speed from a rAF loop, then taps through the
five departments; reports p50 / p95 / jank% (frames over 25 ms) for each, and the film's state while
you're down there (it must be parked: no brain drawing under the sections).
usage: python tools/sections_scroll.py [page.html] [rate] [w h]"""
import pathlib, json, sys, statistics as st
from playwright.sync_api import sync_playwright

base = pathlib.Path(__file__).resolve().parent.parent
page = base / (sys.argv[1] if len(sys.argv) > 1 else "index.html")
RATE = float(sys.argv[2]) if len(sys.argv) > 2 else 4
W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (390, 844)
ARGS = ["--enable-gpu", "--ignore-gpu-blocklist"]
SWEEP = """async ([y0, y1, ms]) => {
  const ft = []; let lt = 0;
  const ob = new PerformanceObserver((l) => { for (const e of l.getEntries()) lt += e.duration; });
  try { ob.observe({ type: 'longtask' }); } catch (e) {}
  await new Promise((done) => {
    let t0 = 0, last = 0;
    function tick(t) {
      if (!t0) t0 = t; else ft.push(t - last);
      last = t;
      const k = Math.min(1, (t - t0) / ms);
      scrollTo(0, y0 + (y1 - y0) * k);
      if (k < 1) requestAnimationFrame(tick); else done();
    }
    requestAnimationFrame(tick);
  });
  ob.disconnect();
  return { ft, lt };
}"""
TAPS = """async () => {
  const ft = []; let last = 0, run = true;
  (function tick(t) { if (last) ft.push(t - last); last = t; if (run) requestAnimationFrame(tick); })(performance.now());
  for (const k of ['sales', 'hiring', 'pr', 'ops', 'marketing']) {
    document.querySelector('.dtab[data-k=' + k + ']').click();
    await new Promise((r) => setTimeout(r, 700));
  }
  run = false;
  return { ft, lt: 0 };
}"""
def summary(r):
    ft = r["ft"][2:] or [0]
    return {"frames": len(ft), "p50": round(st.median(ft), 1), "p95": round(sorted(ft)[int(len(ft) * 0.95) - 1], 1),
            "jank%": round(100 * sum(1 for f in ft if f > 25) / len(ft), 1), "longtask_ms": round(r["lt"])}

with sync_playwright() as p:
    b = p.chromium.launch(channel="chromium", args=ARGS)
    ctx = b.new_context(viewport={"width": W, "height": H}, device_scale_factor=3 if W < 700 else 1, is_mobile=W < 700, has_touch=W < 700)
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(page.as_uri()); pg.wait_for_timeout(1500)
    cdp = ctx.new_cdp_session(pg); cdp.send("Emulation.setCPUThrottlingRate", {"rate": RATE})
    rep = {}
    y0 = pg.evaluate("(document.getElementById('what') || document.body).getBoundingClientRect().top + scrollY - innerHeight * 0.3")
    y1 = pg.evaluate("document.documentElement.scrollHeight - innerHeight")
    pg.evaluate(f"scrollTo(0, {y0})"); pg.wait_for_timeout(1500)
    rep["scroll_down"] = summary(pg.evaluate(SWEEP, [y0, y1, 9000]))
    pg.wait_for_timeout(800)
    rep["scroll_up"] = summary(pg.evaluate(SWEEP, [y1, y0, 9000]))
    if pg.locator("#services").count():
        pg.evaluate("document.getElementById('services').scrollIntoView()"); pg.wait_for_timeout(1500)
        rep["switch_departments"] = summary(pg.evaluate(TAPS))
    rep["errors"] = errs
    print(json.dumps(rep, indent=1))
    b.close()
