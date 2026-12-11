import pathlib, re, json
from playwright.sync_api import sync_playwright
import importlib.util as _iu
_sp = _iu.spec_from_file_location("_serve", pathlib.Path(__file__).resolve().parent / "_serve.py")
_sv = _iu.module_from_spec(_sp); _sp.loader.exec_module(_sv)
ORIGIN = _sv.serve(pathlib.Path(__file__).resolve().parent.parent)
HERE = pathlib.Path(__file__).resolve().parent.parent  # the site folder this copy of the tools lives in
url = (ORIGIN + "/" + "index.html")
out = HERE / "preview"; out.mkdir(exist_ok=True)
errs = []
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    # the boxes open the product's sign-up page; answer it here with a stub so the test runs offline
    pg.route("**/signup*", lambda r: r.fulfill(status=200, content_type="text/html", body="<title>stub signup</title>"))
    pg.goto(url)
    pg.wait_for_function("document.fonts.status === 'loaded' && !!window.__film")
    bar_cta = pg.evaluate("document.querySelector('.bar-cta').href")
    login = pg.evaluate("(document.querySelector('.bar-login') || {}).href || null")
    # scroll to the end of the film for real, so progress() is 1 without the debug freeze
    pg.evaluate("window.scrollTo(0, document.getElementById('film').offsetTop + document.getElementById('film').offsetHeight - innerHeight)")
    pg.wait_for_function('() => { const s = window.__film && __film.state(); return s && s.p === 1 && !s.held; }', timeout=15000)  # 10 Dec: the end of the film plays on a clock
    nodes = {n["id"]: n for n in pg.evaluate("__film.nodes()")}
    m = nodes["hiring"]
    pg.mouse.move(m["x"], m["y"])
    pg.wait_for_timeout(300)
    cursor = pg.evaluate("document.getElementById('c').style.cursor")
    pg.screenshot(path=str(out / "7-hover-hiring.png"))
    # tapping a department flies into its page now (all five built, 7 Dec): tools/test_depts.py checks that
    toast = "n/a: departments fly in (see test_depts.py)"
    # drag a leaf 120px and check it moved, then springs home
    l = {n["id"]: n for n in pg.evaluate("__film.nodes()")}["linkedin"]
    pg.mouse.move(l["x"], l["y"]); pg.mouse.down()
    pg.mouse.move(l["x"] + 60, l["y"] + 40, steps=5); pg.mouse.move(l["x"] + 120, l["y"] + 80, steps=5)
    pg.wait_for_timeout(100)
    dragged = {n["id"]: n for n in pg.evaluate("__film.nodes()")}["linkedin"]["ox"]
    pg.screenshot(path=str(out / "9-drag.png"))
    pg.mouse.up(); pg.wait_for_timeout(1500)
    home = {n["id"]: n for n in pg.evaluate("__film.nodes()")}["linkedin"]["ox"]
    # the film's box: typing then Enter opens sign-up, and the task never rides in the address
    pg.click("#task"); pg.keyboard.type("Write my launch post")
    with pg.expect_navigation(): pg.keyboard.press("Enter")
    film_box = pg.url
    # the box at the end of the page does the same
    pg.goto(url); pg.wait_for_function("!!window.__film")
    pg.evaluate("document.getElementById('start').scrollIntoView()"); pg.wait_for_timeout(600)
    pg.fill("#startTask", "Plan my hiring post")
    with pg.expect_navigation(): pg.press("#startTask", "Enter")
    end_box = pg.url
    note = {"bar_cta": bar_cta, "login": login, "film_box": film_box, "end_box": end_box,
            "task_in_url": ("launch" in film_box.lower()) or ("hiring" in end_box.lower())}
    b.close()
print(json.dumps({"cursor": cursor, "toast": toast, "dragged_ox": round(dragged, 1), "after_release_ox": round(home, 1), "note": note, "errors": errs}, indent=1))
