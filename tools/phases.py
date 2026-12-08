"""Frame cost per phase of the film, phone viewport, real GPU, CPU slowed 4x.
Drives the story with __filmQ (raw scroll) from a rAF loop, so each phase is swept at a steady
speed; reports p50 / p95 / jank% (frames over 25 ms) and long-task time per phase.
usage: python phases.py <file.html> [rate] [w h]"""
import pathlib, json, sys, statistics as st
from playwright.sync_api import sync_playwright

src = pathlib.Path(sys.argv[1]).resolve().as_uri()
RATE = float(sys.argv[2]) if len(sys.argv) > 2 else 4
W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (390, 844)
MOBILE = W < 700
PHASES = [("pile", 0.0, 0.05), ("flood", 0.05, 0.23), ("gather+form", 0.23, 0.6),
          ("light", 0.6, 0.9), ("brain+box", 0.9, 1.0)]
SWEEP = """async ([q0, q1, ms]) => {
  const ft = []; let lt = 0;
  const ob = new PerformanceObserver((l) => { for (const e of l.getEntries()) lt += e.duration; });
  try { ob.observe({ type: 'longtask' }); } catch (e) {}
  await new Promise((done) => {
    let t0 = 0, last = 0;
    function tick(t) {
      if (!t0) t0 = t; else ft.push(t - last);
      last = t;
      const k = Math.min(1, (t - t0) / ms);
      window.__filmQ = q0 + (q1 - q0) * k;
      if (k < 1) requestAnimationFrame(tick); else done();
    }
    requestAnimationFrame(tick);
  });
  ob.disconnect();
  return { ft, lt };
}"""
IDLE = """async (ms) => {
  const ft = []; let lt = 0;
  const ob = new PerformanceObserver((l) => { for (const e of l.getEntries()) lt += e.duration; });
  try { ob.observe({ type: 'longtask' }); } catch (e) {}
  await new Promise((done) => { let t0 = 0, last = 0;
    (function tick(t) { if (!t0) t0 = t; else ft.push(t - last); last = t; if (t - t0 < ms) requestAnimationFrame(tick); else done(); })(performance.now());
    requestAnimationFrame(function f(t){}); });
  ob.disconnect(); return { ft, lt };
}"""


def stats(r):
    ft = [x for x in r["ft"] if x > 0]
    s = sorted(ft)
    return {"frames": len(ft), "p50": round(st.median(s), 1), "p95": round(s[int(len(s) * 0.95) - 1], 1),
            "max": round(s[-1], 1), "jank%": round(100 * sum(1 for x in ft if x > 25) / len(ft), 1),
            "longtask_ms": round(r["lt"])}


res = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(channel="chromium", args=["--enable-gpu", "--ignore-gpu-blocklist"])
    ctx = b.new_context(viewport={"width": W, "height": H}, device_scale_factor=3 if MOBILE else 1,
                        is_mobile=MOBILE, has_touch=MOBILE)
    pg = ctx.new_page()
    cdp = ctx.new_cdp_session(pg)
    t_nav = pg.evaluate("0")
    pg.goto(src)
    pg.wait_for_function("document.fonts.status === 'loaded' && !!window.__film")
    pg.wait_for_timeout(1500)
    cdp.send("Emulation.setCPUThrottlingRate", {"rate": RATE})
    for name, q0, q1 in PHASES:
        pg.evaluate("q => { window.__filmQ = q; }", q0)
        pg.wait_for_timeout(400)
        res[name] = stats(pg.evaluate(SWEEP, [q0, q1, 3000]))
    pg.evaluate("window.__filmQ = 0.97")
    pg.wait_for_timeout(1200)
    res["brain idle"] = stats(pg.evaluate(IDLE, 3000))
    b.close()
print(json.dumps(res))
