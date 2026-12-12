"""A drag must end when the release is missed: blur, and a buttonless mouse move."""
import pathlib, re, json
from playwright.sync_api import sync_playwright
import importlib.util as _iu
_sp = _iu.spec_from_file_location("_serve", pathlib.Path(__file__).resolve().parent / "_serve.py")
_sv = _iu.module_from_spec(_sp); _sp.loader.exec_module(_sv)
ORIGIN = _sv.serve(pathlib.Path(__file__).resolve().parent.parent)
url = (ORIGIN + "/index.html")
errs = []
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_function("document.fonts.status === 'loaded' && !!window.__film")
    pg.evaluate("window.scrollTo(0, document.getElementById('film').offsetTop + document.getElementById('film').offsetHeight - innerHeight)")
    pg.wait_for_function('() => { const s = window.__film && __film.state(); return s && s.p === 1 && !s.held; }', timeout=15000)  # 10 Dec: the end of the film plays on a clock
    get = lambda: {n["id"]: n for n in pg.evaluate("__film.nodes()")}["hi_post"]
    n = get(); pg.mouse.move(n["x"], n["y"]); pg.mouse.down()
    pg.mouse.move(n["x"] - 200, n["y"] - 60, steps=6)
    held = get()["ox"]
    pg.evaluate("window.dispatchEvent(new Event('blur'))")
    pg.mouse.move(n["x"] - 400, n["y"] - 100, steps=6)   # still 'pressed' in Playwright, but the drag is gone
    pg.wait_for_timeout(1500)
    after_blur = get()["ox"]
    pg.mouse.up()
    # case 2: the page sees a move with no button held while a drag is open
    n = get(); pg.mouse.move(n["x"], n["y"]); pg.mouse.down(); pg.mouse.move(n["x"] - 150, n["y"], steps=4)
    pg.evaluate("""(() => { const c = document.getElementById('c'); const r = c.getBoundingClientRect();
      c.dispatchEvent(new PointerEvent('pointermove', {clientX: r.left + 100, clientY: r.top + 100, buttons: 0, pointerType: 'mouse', bubbles: true})); })()""")
    pg.wait_for_timeout(1500)
    after_free_move = get()["ox"]
    pg.mouse.up()
    b.close()
print(json.dumps({"held_ox": round(held), "after_blur_ox": round(after_blur, 1), "after_buttonless_move_ox": round(after_free_move, 1), "errors": errs}))
