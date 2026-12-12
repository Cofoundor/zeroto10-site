# Shipping the site to the domain

Status (9 Dec 2026, evening): **ready to ship, not shipped.** Nothing has been deployed, pushed or pointed at
a domain. Each step below that touches the outside world waits for the founder's go.

## What is ready

- **Sign-up is wired.** The bar's "Sign up" button, the film's task box and the box at the end of
  the page all open the product's sign-up page; "Log in" sits beside the button and in the phone
  menu. The typed task is not passed along (no personal data in addresses). All links live in one
  list at the top of `bar.js` (`LINKS`): change them there when the product moves domain.
- **Nine pages.** Home, About us, LinkedIn, Pricing, and the five departments (Marketing, Sales,
  Hiring, PR, Ops). No "live" or "on the way" labels anywhere: the site sells the vision.
- **Share preview.** Every page has a title, a description, a share image (1200×630, with alt text),
  a favicon and a phone home-screen icon. The two guides, How it works, Pricing and LinkedIn have
  their own card (`og/<page>.png`); the rest use `og.png`, the formed brain with the task box.
- **Legal.** The footer links to the live Privacy and Terms pages on www.zeroto10.xyz.
- **The release folder.** `python -I -X utf8 tools/make_release.py` (www.zeroto10.in by default;
  `--base` for another domain) writes `release/`: only the files a visitor loads (31 files, about 1.3 MB), each page's share
  tags pointed at that domain, plus `robots.txt`, `sitemap.xml` and `staticwebapp.config.json`
  (Azure Static Web Apps: unknown addresses get a real 404, a few safe headers). Rebuild it after
  every change; never edit `release/` by hand.
- **Checked in Chrome and in Safari's engine (WebKit)** (desktop 1440, 940–1280, phone 390 and an
  iPhone 13): no errors, nothing left hidden, no sideways scroll, the bar fits at every width,
  every department page flies in and works. (Tap-target sizes were not re-measured after 9 Dec.)

Serve `release/`, never the repo root (any host: on Vercel, Output Directory = `release`).

## Still open before it goes live

1. **A real iPhone.** Safari's engine passes here; one look on a real phone is still worth it.
2. **The product's sign-up page shows a "PREVIEW" badge.** That is the product's page, not the
   site's: decide whether it goes before visitors are sent there.
3. No analytics on the site yet.

## Two ways to put it on the domain

**A. Its own Azure Static Web App on www.zeroto10.in (recommended).** Nothing on the live .xyz
site changes, and it can be checked on its own azurestaticapps.net address before the domain is
pointed at it.
1. Build: `python -I -X utf8 tools/make_release.py`
2. Create a Static Web App (Free plan) in the same Azure account as the live site, and upload
   `release/` with the SWA CLI (`swa deploy ./release --env production`) or a small repo + action.
3. Check it on the azurestaticapps.net address it gets (all twelve pages, the share previews, sign-up).
4. In the SWA's Custom domains, add `www.zeroto10.in`; at the .in registrar add the CNAME it asks
   for. Point the bare `zeroto10.in` at www with the registrar's forwarding.
5. Later, if wanted: send www.zeroto10.xyz to .in.

**B. Replace the homepage of the live site (`landing/`).** Keeps everything on .xyz, including
/privacy, /terms and /waitlist, but `landing/` is a React app connected to Lovable: the film's
pages would have to sit in its `public/` folder and its home route would have to hand over to
them. Push to master deploys straight to production, so this goes through a pull request and a
preview first. More work and more risk to the live site.
