"""Marketing page v3: interrupting answers, a still scroll while typing, dots, typed questions,
approve, phone overflow + tabs; then the film's flight in and back, and the home brain's new branch."""
import pathlib, re, json
from playwright.sync_api import sync_playwright
import importlib.util as _iu
_sp = _iu.spec_from_file_location("_serve", pathlib.Path(__file__).resolve().parent / "_serve.py")
_sv = _iu.module_from_spec(_sp); _sp.loader.exec_module(_sv)
ORIGIN = _sv.serve(pathlib.Path(__file__).resolve().parent.parent)
base = pathlib.Path(__file__).resolve().parent.parent  # this checkout, not main
mk = (ORIGIN + "/" + "marketing.html"); film = (ORIGIN + "/" + "index.html")
out = base / "preview" / "marketing"
errors, rep = [], {}
def watch(pg):
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.on("console", lambda m: m.type == "error" and errors.append(m.text))
def ready(pg):
    pg.wait_for_function("!document.documentElement.classList.contains('wait')"); pg.wait_for_timeout(900)
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900}); watch(pg)
    pg.goto(mk); ready(pg)
    pg.screenshot(path=str(out / "v3-desk-1-open.png"))
    # ask, then interrupt mid-typing
    pg.get_by_role("button", name="What exactly will you do?").click(); pg.wait_for_timeout(900)
    pg.get_by_role("button", name="Who checks the work?").click()
    rep["first_finished_steps"] = pg.locator(".ex").first.locator(".steps li").count()
    # the scroll must not chase the text while it types
    tops = []
    for _ in range(8):
        tops.append(pg.evaluate("document.getElementById('thread').scrollTop")); pg.wait_for_timeout(250)
    rep["scroll_during_typing"] = tops
    pg.wait_for_timeout(800)
    pg.screenshot(path=str(out / "v3-desk-2-checks.png"))
    # the red dot
    pg.locator("#thread").evaluate("t => t.scrollTo(0, 0)"); pg.wait_for_timeout(400)
    n = [x for x in pg.evaluate("__mkt.nodes()") if x["id"] == "approve"][0]
    bx = pg.locator("#brain").bounding_box()
    pg.mouse.click(bx["x"] + n["x"], bx["y"] + n["y"]); pg.wait_for_timeout(3600)
    rep["red_answer"] = pg.locator(".ex").last.locator(".lead").inner_text()
    pg.screenshot(path=str(out / "v3-desk-3-red.png"))
    for q, key in [("how much will this cost me", "cost"), ("do you do whatsapp", "wa"), ("can you make a podcast", "pod")]:
        pg.fill("#q", q); pg.press("#q", "Enter"); pg.wait_for_timeout(3400)
        rep["typed_" + key] = pg.locator(".ex").last.locator(".lead").inner_text()[:70]
    pg.locator('[data-id="post"] .btn').first.click(); pg.wait_for_timeout(300)
    pg.get_by_role("button", name="Approve").click(); pg.wait_for_timeout(400)
    rep["needs_left"] = pg.locator("#nNeeds").inner_text()
    rep["running_top"] = pg.locator("#running .rowi b").first.inner_text()
    pg.screenshot(path=str(out / "v3-desk-4-after.png"))
    pg.close()
    # phone
    for (w, h, tag) in [(390, 844, "iphone"), (360, 740, "android")]:
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=2, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); watch(pg)
        pg.goto(mk); ready(pg)
        rep[tag + "_overflow"] = pg.evaluate("[document.documentElement.scrollWidth, innerWidth, document.querySelector('.thread').scrollWidth, document.querySelector('.thread').clientWidth]")
        pg.screenshot(path=str(out / f"v3-{tag}-1-open.png"))
        pg.get_by_role("button", name="What exactly will you do?").tap(); pg.wait_for_timeout(3800)
        pg.screenshot(path=str(out / f"v3-{tag}-2-answer.png"))
        n = [x for x in pg.evaluate("__mkt.nodes()") if x["id"] == "linkedin"][0]
        pg.locator("#thread").evaluate("t => t.scrollTo(0, 0)"); pg.wait_for_timeout(300)
        bx = pg.locator("#brain").bounding_box()
        pg.touchscreen.tap(bx["x"] + n["x"], bx["y"] + n["y"]); pg.wait_for_timeout(3800)
        pg.screenshot(path=str(out / f"v3-{tag}-3-linkedin.png"))
        pg.get_by_role("button", name="See it in Work →").last.tap(); pg.wait_for_timeout(500)
        rep[tag + "_work_tab"] = pg.evaluate("document.getElementById('floor').classList.contains('show-work')")
        pg.screenshot(path=str(out / f"v3-{tag}-4-work.png"))
        ctx.close()
    # film: the home brain's Marketing branch, the flight in, and back
    pg = b.new_page(viewport={"width": 1440, "height": 900}); watch(pg)
    pg.goto(film); pg.wait_for_function("document.fonts.status === 'loaded' && !!window.__film"); pg.wait_for_timeout(400)
    pg.evaluate("window.__filmP = 1"); pg.wait_for_timeout(1500)
    ids = [x["id"] for x in pg.evaluate("__film.nodes()")]
    rep["home_has"] = {k: k in ids for k in ("whatsapp", "st_fast", "mk_approve", "meta", "linkedin")}
    rep["home_named_red"] = "mk_approve" in pg.evaluate("__film.named()")
    pg.screenshot(path=str(out / "v3-home-brain.png"))
    m = [x for x in pg.evaluate("__film.nodes()") if x["id"] == "marketing"][0]
    pg.mouse.click(m["x"], m["y"])
    pg.wait_for_url("**/marketing.html", timeout=5000); rep["flew_to"] = pg.url.rsplit("/", 1)[-1]
    ready(pg)
    pg.click("#back" if pg.locator("#back").is_visible() else ".bar-logo"); pg.wait_for_url(re.compile(r".*/(index\.html)?#brain$"), timeout=5000); pg.wait_for_timeout(1500)
    rep["back_box"] = pg.evaluate("document.getElementById('ask').className")
    b.close()
print(json.dumps({"errors": errors, "rep": rep}, indent=1, ensure_ascii=False))
