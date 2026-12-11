"""Build the shippable copy of the site into site-film/release/.

    python -I -X utf8 tools/make_release.py                       # for https://www.zeroto10.in (the default since 11 Dec)
    python -I -X utf8 tools/make_release.py --base https://example.test

Copies only what a visitor loads (no tools/, preview/, notes), points the share image and each
page's own address at the domain it will live on, and adds robots.txt, sitemap.xml and the Azure
Static Web Apps config. It deploys nothing: see SHIP.md for the steps.
"""
import argparse, datetime, json, pathlib, re, shutil, subprocess

SITE = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["index.html", "about.html", "linkedin.html", "pricing.html",
         "marketing.html", "sales.html", "hiring.html", "pr.html", "ops.html",
         "how-it-works.html", "allya-vs-marketing-agency.html", "linkedin-ghostwriter-cost-india.html"]
FILES = PAGES + ["bar.css", "bar.js", "sections.css", "sections.js", "thread.css",
                 "favicon.ico", "favicon-32.png", "apple-touch-icon.png", "og.png",
                 "assets/zeroto10-logo.png"]
# T4 (11 Dec): a page with its own share card (og/<slug>.png) uses it; the rest use og.png
OG = sorted(p.name for p in (SITE / "og").glob("*.png")) if (SITE / "og").is_dir() else []
FILES += [f"og/{n}" for n in OG]

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="https://www.zeroto10.in", help="where the site will live, no trailing slash")
ap.add_argument("--out", default=str(SITE / "release"))
ap.add_argument("--llms", action="store_true", help="also copy llms.txt (optional; not a ranking or citation factor)")
a = ap.parse_args()
base = a.base.rstrip("/")
out = pathlib.Path(a.out).resolve()
if out == SITE or SITE not in out.parents:
    raise SystemExit(f"refusing to write outside site-film/: {out}")
if out.exists():
    shutil.rmtree(out)

for f in FILES:
    src = SITE / f
    if not src.exists():
        raise SystemExit(f"missing: {f}")
    dst = out / f
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)

DEPTS = {"marketing.html": "Marketing", "sales.html": "Sales", "hiring.html": "Hiring", "pr.html": "PR", "ops.html": "Ops"}


def jsonld(page, base):
    """SEO audit 9 Dec 2026: the page's JSON-LD (schema/<page>.json, or the department template)
    with the site's domain swapped in. json.loads fails the build if a block doesn't parse."""
    sd = SITE / "schema"
    own, tpl = sd / page.replace(".html", ".json"), sd / "dept.template.json"
    if own.exists():
        raw = own.read_text(encoding="utf-8")
    elif page in DEPTS and tpl.exists():
        html = (SITE / page).read_text(encoding="utf-8")
        desc = re.search(r'<meta name="description" content="([^"]*)"', html).group(1)
        raw = (tpl.read_text(encoding="utf-8").replace("{slug}", page[:-5]).replace("{name}", DEPTS[page])
               .replace("{description}", json.dumps(desc)[1:-1]))
    else:
        return ""
    raw = raw.replace("https://www.zeroto10.in", base)
    return json.dumps(json.loads(raw), ensure_ascii=False, indent=1).replace("</", "<\\/")


def lastmod(page):
    """The page's last commit date (today if git can't say), for the sitemap."""
    try:
        d = subprocess.run(["git", "-C", str(SITE), "log", "-1", "--format=%cs", "--", page],
                           capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception:
        d = ""
    return d or datetime.date.today().isoformat()


for page in PAGES:
    p = out / page
    s = p.read_text(encoding="utf-8")
    url = base + "/" if page == "index.html" else f"{base}/{page}"
    s = re.sub(r'<meta name="claude:search" content="[^"]*" />\n', "", s)  # only for the claude.ai phone link
    card = f"og/{page[:-5]}.png" if f"{page[:-5]}.png" in OG else "og.png"
    title = re.search(r'<meta property="og:title" content="([^"]*)"', s)
    alt = title.group(1) if title else "Allya"
    s, n = re.subn(r'<meta property="og:image" content="[^"]*" />',
                   f'<meta property="og:image" content="{base}/{card}" />\n'
                   f'<meta property="og:image:alt" content="{alt}" />\n'
                   f'<meta property="og:url" content="{url}" />\n'
                   f'<link rel="canonical" href="{url}" />', s, count=1)
    if n != 1:
        raise SystemExit(f"{page}: no og:image line to point at {base}")
    ld = jsonld(page, base)
    if ld:
        s = s.replace("</head>", f'<script type="application/ld+json">\n{ld}\n</script>\n</head>', 1)
    p.write_text(s, encoding="utf-8", newline="\n")  # LF, like the repo (Windows would write CRLF)

# every local file a page asks for must be in the release
missing = []
for page in PAGES:
    s = (out / page).read_text(encoding="utf-8")
    for ref in re.findall(r'(?:src|href)="([^"#:]+)"', s):
        if not (out / ref).exists():
            missing.append(f"{page} -> {ref}")
if missing:
    raise SystemExit("broken local links:\n  " + "\n  ".join(missing))

(out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n",
                                encoding="utf-8", newline="\n")
urls = "".join(f"  <url><loc>{base + '/' if p == 'index.html' else base + '/' + p}</loc><lastmod>{lastmod(p)}</lastmod></url>\n"
               for p in PAGES)
(out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                 '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n",
                                 encoding="utf-8", newline="\n")
# A real 404 page. The homepage as a 404 body breaks on nested paths (/a/b): its links are relative.
(out / "404.html").write_text("""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8" /><meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Page not found · Allya</title><meta name="robots" content="noindex" /><link rel="icon" href="/favicon.ico" />
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#0a0a0a;color:#f3f4f6;
font:500 18px/1.5 system-ui,sans-serif;text-align:center;padding:24px}h1{font-weight:500}a{color:#f3f4f6}</style></head>
<body><main><h1>This page isn't here.</h1>
<p><a href="/">Home</a> · <a href="/pricing.html">Pricing</a> · <a href="/about.html">About us</a></p></main></body></html>
""", encoding="utf-8", newline="\n")
if a.llms and (SITE / "llms.txt").exists():
    shutil.copy2(SITE / "llms.txt", out / "llms.txt")
# Azure Static Web Apps: an unknown address shows the homepage with a real 404 status,
# and a few safe headers. Nothing is cached long, because the file names don't change between versions.
(out / "staticwebapp.config.json").write_text(json.dumps({
    "responseOverrides": {"404": {"rewrite": "/404.html", "statusCode": 404}},
    "globalHeaders": {
        "X-Content-Type-Options": "nosniff",
        "Referrer-Policy": "strict-origin-when-cross-origin",
        "X-Frame-Options": "SAMEORIGIN",
        "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
    },
    "mimeTypes": {".json": "application/json"},
}, indent=2) + "\n", encoding="utf-8")

total = sum(f.stat().st_size for f in out.rglob("*") if f.is_file())
print(f"release/ for {base}: {len(list(out.rglob('*.*')))} files, {total / 1024:.0f} KB")
