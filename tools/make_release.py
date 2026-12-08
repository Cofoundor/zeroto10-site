"""Build the shippable copy of the site into site-film/release/.

    python -I -X utf8 tools/make_release.py                       # for https://www.zeroto10.xyz
    python -I -X utf8 tools/make_release.py --base https://www.zeroto10.in

Copies only what a visitor loads (no tools/, preview/, notes), points the share image and each
page's own address at the domain it will live on, and adds robots.txt, sitemap.xml and the Azure
Static Web Apps config. It deploys nothing: see SHIP.md for the steps.
"""
import argparse, json, pathlib, re, shutil

SITE = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["index.html", "about.html", "linkedin.html", "pricing.html",
         "marketing.html", "sales.html", "hiring.html", "pr.html", "ops.html"]
FILES = PAGES + ["bar.css", "bar.js", "sections.css", "sections.js",
                 "favicon.ico", "favicon-32.png", "apple-touch-icon.png", "og.png",
                 "assets/zeroto10-logo.png"]

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="https://www.zeroto10.xyz", help="where the site will live, no trailing slash")
ap.add_argument("--out", default=str(SITE / "release"))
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

for page in PAGES:
    p = out / page
    s = p.read_text(encoding="utf-8")
    url = base + "/" if page == "index.html" else f"{base}/{page}"
    s = re.sub(r'<meta name="claude:search" content="[^"]*" />\n', "", s)  # only for the claude.ai phone link
    s, n = re.subn(r'<meta property="og:image" content="[^"]*" />',
                   f'<meta property="og:image" content="{base}/og.png" />\n'
                   f'<meta property="og:url" content="{url}" />\n'
                   f'<link rel="canonical" href="{url}" />', s, count=1)
    if n != 1:
        raise SystemExit(f"{page}: no og:image line to point at {base}")
    p.write_text(s, encoding="utf-8")

# every local file a page asks for must be in the release
missing = []
for page in PAGES:
    s = (out / page).read_text(encoding="utf-8")
    for ref in re.findall(r'(?:src|href)="([^"#:]+)"', s):
        if not (out / ref).exists():
            missing.append(f"{page} -> {ref}")
if missing:
    raise SystemExit("broken local links:\n  " + "\n  ".join(missing))

(out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")
urls = "".join(f"  <url><loc>{base + '/' if p == 'index.html' else base + '/' + p}</loc></url>\n" for p in PAGES)
(out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                 '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n",
                                 encoding="utf-8")
# Azure Static Web Apps: an unknown address shows the homepage with a real 404 status,
# and a few safe headers. Nothing is cached long, because the file names don't change between versions.
(out / "staticwebapp.config.json").write_text(json.dumps({
    "responseOverrides": {"404": {"rewrite": "/index.html", "statusCode": 404}},
    "globalHeaders": {
        "X-Content-Type-Options": "nosniff",
        "Referrer-Policy": "strict-origin-when-cross-origin",
        "X-Frame-Options": "SAMEORIGIN",
    },
    "mimeTypes": {".json": "application/json"},
}, indent=2) + "\n", encoding="utf-8")

total = sum(f.stat().st_size for f in out.rglob("*") if f.is_file())
print(f"release/ for {base}: {len(list(out.rglob('*.*')))} files, {total / 1024:.0f} KB")
