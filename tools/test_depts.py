"""Hiring, PR, Sales and Ops pages (7 Dec 2026), each at 1440x900 and a 390x844 phone (DPR 3):
no sideways overflow, no brain-card names overlapping or spilling, chips answer, an interrupted
answer finishes, typed questions hit the right answer, Approve moves the item, the phone's Work
tab; then the flight in from the home brain and Back. Screenshots go to preview/<department>/.
usage: python tools/test_depts.py [dept ...]"""
import pathlib, re, json, sys
from playwright.sync_api import sync_playwright
import importlib.util as _iu
_sp = _iu.spec_from_file_location("_serve", pathlib.Path(__file__).resolve().parent / "_serve.py")
_sv = _iu.module_from_spec(_sp); _sp.loader.exec_module(_sv)
ORIGIN = _sv.serve(pathlib.Path(__file__).resolve().parent.parent)

base = pathlib.Path(__file__).resolve().parent.parent
film = (ORIGIN + "/" + "index.html")
ARGS = ["--enable-gpu", "--ignore-gpu-blocklist"]
TYPED = {  # a question a visitor might type → the answer id it must land on
    "hiring": [("how much does this cost", "cost"), ("can you post on naukri", "notyet"), ("who reads the resumes", "screen"), ("write a job description", "role")],
    "pr": [("can you get me in a newspaper", "fallback"), ("pitch a journalist for me", "pitches"), ("can you guarantee coverage", "notyet"), ("write my funding announcement", "news")],
    "sales": [("do you do cold calls", "notyet"), ("who builds the lead list", "leads"), ("will you follow up when they ghost", "followups"), ("update hubspot", "crm")],
    "ops": [("can you do my gst", "notyet"), ("write the investor update", "investor"), ("what about my calendar", "calendar"), ("is it just chatgpt", "chatgpt")],
}
errors, rep = [], {}
def watch(pg, tag):
    pg.on("pageerror", lambda e: errors.append(f"{tag}: {e}"))
    pg.on("console", lambda m: m.type == "error" and errors.append(f"{tag}: {m.text}"))
def ready(pg):
    pg.wait_for_function("!document.documentElement.classList.contains('wait')"); pg.wait_for_timeout(900)
def lead_of(pg):
    return pg.locator(".ex").last.locator(".lead").inner_text()
def collisions(pg):
    L = pg.evaluate("__dept.labels()")
    bad = []
    for i, a in enumerate(L):
        if a["l"] < 0 or a["r"] > a["cw"] or a["t"] < 0 or a["b"] > a["ch"]: bad.append(("edge", a["id"]))
        for b in L[i + 1:]:
            if a["l"] < b["r"] and a["r"] > b["l"] and a["t"] < b["b"] and a["b"] > b["t"]: bad.append((a["id"], b["id"]))
    return bad

depts = sys.argv[1:] or ["hiring", "pr", "sales", "ops"]
with sync_playwright() as pw:
    br = pw.chromium.launch(channel="chromium", args=ARGS)
    for d in depts:
        url = (ORIGIN + "/" + f"{d}.html"); out = base / "preview" / d; out.mkdir(parents=True, exist_ok=True)
        A = None
        for tag, opts in [("desk", dict(viewport={"width": 1440, "height": 900})),
                          ("phone", dict(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True))]:
            ctx = br.new_context(**opts); pg = ctx.new_page(); watch(pg, f"{d}/{tag}")
            pg.goto(url); ready(pg)
            r = rep.setdefault(f"{d}/{tag}", {})
            r["overflow_x"] = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
            r["label_collisions"] = collisions(pg)
            pg.screenshot(path=str(out / f"{tag}-1-open.png"))
            chips = pg.locator("#chips .chip")
            first, second = chips.nth(0).inner_text(), chips.nth(1).inner_text()
            click = (lambda loc: loc.tap()) if tag == "phone" else (lambda loc: loc.click())
            click(chips.nth(0)); pg.wait_for_timeout(700)
            click(pg.locator("#chips .chip", has_text=second))  # interrupts the first answer
            ex0 = pg.locator(".ex").first
            r["interrupted_finished"] = ex0.locator(".steps li").count() >= 2 and len(ex0.locator(".lead").inner_text()) > 20
            pg.wait_for_timeout(3200)
            r["chip_answer"] = lead_of(pg)[:80]
            pg.screenshot(path=str(out / f"{tag}-2-chip.png"))
            # typed questions
            hits = {}
            for q, want in TYPED[d]:
                pg.fill("#q", q); pg.press("#q", "Enter"); pg.wait_for_timeout(250)
                pg.evaluate("1")  # let the answer start, then interrupt with the next one
                got = pg.evaluate("""(q) => { const R = [...document.querySelectorAll('.ex')]; return R.length; }""", q)
                hits[q] = want
            pg.wait_for_timeout(3200)
            leads = pg.locator(".ex .lead").all_inner_texts()[-len(TYPED[d]):]
            if A is None:
                A = pg.evaluate("""() => { const s = [...document.scripts].map(x => x.textContent).join(''); const m = s.match(/const A = (\\{.*?\\});\\n/s); return JSON.parse(m[1]); }""")
            r["typed"] = {q: (lead == A[want]["lead"]) or lead for (q, want), lead in zip(TYPED[d], leads)}
            pg.screenshot(path=str(out / f"{tag}-3-typed.png"))
            # the red dot on the brain card
            pg.locator("#thread").evaluate("t => t.scrollTo(0, 0)"); pg.wait_for_timeout(400)
            n = [x for x in pg.evaluate("__dept.nodes()") if x["id"] == "approve"][0]
            bx = pg.locator("#brain").bounding_box()
            if tag == "phone": pg.touchscreen.tap(bx["x"] + n["x"], bx["y"] + n["y"])
            else: pg.mouse.click(bx["x"] + n["x"], bx["y"] + n["y"])
            pg.wait_for_timeout(3400)
            r["red_dot_answer"] = lead_of(pg)[:60]
            # Approve moves the waiting item into Running
            if tag == "phone": pg.locator("#tabWork").tap(); pg.wait_for_timeout(300)
            before = pg.evaluate("[needs.children.length, running.children.length]")
            card = pg.locator("#needs .card").first
            card.locator(".btn").first.click(); pg.wait_for_timeout(200)
            card.get_by_role("button", name="Approve").click(); pg.wait_for_timeout(300)
            after = pg.evaluate("[needs.children.length, running.children.length]")
            r["approve_moves"] = after[0] == before[0] - 1 and after[1] == before[1] + 1
            r["approved_row"] = pg.locator("#running .rowi").first.inner_text().replace("\n", " | ")[:90]
            if tag == "phone":
                r["work_tab"] = pg.evaluate("document.getElementById('floor').classList.contains('show-work')")
                r["overflow_x_work"] = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
            pg.screenshot(path=str(out / f"{tag}-4-work.png"), full_page=False)
            ctx.close()
    # the home brain: every red thought named, each department flies in, Back returns
    for tag, opts in [("desk", dict(viewport={"width": 1440, "height": 900})),
                      ("phone", dict(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True))]:
        ctx = br.new_context(**opts); pg = ctx.new_page(); watch(pg, f"home/{tag}")
        pg.goto(film); pg.wait_for_function("document.fonts.status === 'loaded' && !!window.__film"); pg.wait_for_timeout(400)
        pg.evaluate("window.scrollTo(0, document.getElementById('film').offsetTop + document.getElementById('film').offsetHeight - innerHeight)")
        pg.wait_for_function('() => { const s = window.__film && __film.state(); return s && s.p === 1 && !s.held; }', timeout=15000)  # 10 Dec: the end of the film plays on a clock
        # where Back lands: the formed brain with nothing over its lower half (at the very end of the
        # film, pane 2 has risen over Sales and Ops)
        pg.goto("about:blank"); pg.goto(film + "#brain"); pg.wait_for_function("!!window.__film"); pg.wait_for_timeout(2500)
        named = pg.evaluate("__film.named()"); ids = [x["id"] for x in pg.evaluate("__film.nodes()")]
        reds = ["mk_approve", "hi_approve", "pr_approve", "sa_approve", "op_confirm"]
        rep[f"home/{tag}"] = {"reds_named": {k: k in named for k in reds}, "named": f"{len(named)}/{len(ids)}",
                              "unnamed": [i for i in ids if i not in named]}
        pg.screenshot(path=str(base / "preview" / f"home-brain-{tag}.png"))
        for d in depts:
            m = [x for x in pg.evaluate("__film.nodes()") if x["id"] == d][0]
            if tag == "phone": pg.touchscreen.tap(m["x"], m["y"])
            else: pg.mouse.click(m["x"], m["y"])
            try:
                pg.wait_for_url(f"**/{d}.html", timeout=6000); ready(pg)
                pg.screenshot(path=str(base / "preview" / d / f"{tag}-0-flown-in.png"))
                # on phones Home folds into the Menu; the logo goes back to the brain too
                pg.click("#back" if pg.locator("#back").is_visible() else ".bar-logo")
                pg.wait_for_url(re.compile(r".*/(index\.html)?#brain$"), timeout=6000); pg.wait_for_timeout(2500)
                rep[f"home/{tag}"][f"fly_{d}"] = "ok"
            except Exception as e:
                rep[f"home/{tag}"][f"fly_{d}"] = f"FAIL {str(e)[:80]}"
                pg.goto(film); pg.wait_for_timeout(2500)
        ctx.close()
    br.close()
print(json.dumps({"errors": errors, "rep": rep}, indent=1, ensure_ascii=False))
