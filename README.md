# site-film — homepage scroll film (prototype)

> **🟡 PROTOTYPE — local only, not deployed.** Started 6 Dec 2026 in the "website dev" chat.
> The live site is `landing/`; nothing here touches it.
> **8 Dec: ready to ship, not shipped.** Sign-up is wired (every box and the bar's Sign up open the
> product's sign-up; Log in beside it; all addresses in `LINKS` at the top of `bar.js`), every page has
> share tags, `og.png` and a real favicon. `tools/make_release.py --base <domain>` builds `release/`;
> how to put it on the domain, and what's still open, is in `SHIP.md`.

Open `index.html` in a browser and scroll, or serve the folder and open http://127.0.0.1:5190/
(`python -m http.server 5190 --bind 127.0.0.1 --directory C:/Zeroto10.ai/site-film`; 9 Dec: the
Claude app's artifact viewer and its Browser pane both drop clicks or page links, so test locally or in
Chrome). Pages: `index.html` (the film + the sections under it), the five
department pages, and `about.html`; all share the top bar (`bar.css`, `bar.js`). The story: the problem line over a pile of its own tasks →
tasks flood the screen → every task is pulled into the product's brain → the calm box,
"Hand Allya your first task". Pane 2 rises over the brain with the one-liner.

- **Frame 1 (7 Dec 2026, "wobble but make it better"):** the line's own tasks ("Launch the campaign",
  "Cold emails: batch 3", "Send the investor update", plus a few more) land one by one at the bottom.
  Each card rests on the one below, so the sway carries up the stack. The investor update sits half
  over the edge and keeps tipping. The first scroll tips it off onto the floor, then the flood lands
  on the pile. The "Scroll" hint sits between the line and the pile.
- **The light (7 Dec 2026):** the product onboarding's finale wash, same colours. As the last tasks
  reach the centre the hub swells, a circle of lime pours out of it and covers the whole page (nav too),
  holds, then lifts off a brain that's whole; names appear as it lifts.
- **Speed:** scroll is warped (`WARP` in the script). Mess to brain (story 0.46–0.80: the gathering,
  the light, the forming) gets ~3.9× the scroll per unit of story that the rest gets; the line, flood
  and box run at the pace set on 7 Dec. `#film` is 1700vh, and the film eases after the scroll
  (`storyP`) instead of jumping per wheel notch. `?p=` and `__filmP` are story time; `__filmQ` is raw
  scroll (what the recordings use).
- **Phone link (private artifact):** https://claude.ai/artifact/9Mg8PokjfcbDgq7bARJ1Vq — republish with
  `publish_files` (slug `43ac190c-0293-418b-a3c3-8fdba3a588d0`) after each change.
- `preview/` — stills, recorded headlessly. **`film.mp4` is stale (v5, before the pile and the light)**;
  `scratchpad record_film2.py` re-records it at a steady scroll speed. `preview/pile/` has
  frame 1, `preview/light/` the light sequence, `preview/f1-options/` the A (broken brain) vs B (wobble)
  comparison, `preview/angled/` the angled brain on desktop, `preview/phone/v3/` the phone frames.
- The brain is the product's (`product-next` `/brain` ring: 38 nodes, same colours), laid out in
  proportional slices with no panel drawn. (7 Dec: a bigger, denser version with 75 sub-thoughts and
  cross-links was tried and rolled back as "too much"; saved in the scratchpad as `index.v7-dense.bak.html`.) **Then: bigger without extra spacing** — on desktop the box is
  nearly full height, dots ~30% and names ~25% larger, ring kept tight; the red (waiting-on-you)
  thoughts are named first so they never lose their label; labels keep clear of the "Drag a dot" hint.
  **7 Dec, "looks funny… no nodes perpendicular":** departments sit on hand-set angles (`DEPT_DEG`:
  marketing 210°, hiring 286°, PR 342°, sales 58°, ops 134°, clockwise from 3 o'clock), none straight
  up/down/sideways, no two at right angles, all clear of the box. Names smaller (`LS` caps 1.15 desktop,
  1.0 phone); hub and department dots ~20–25% smaller (`R`), tap target unchanged. A red thought that can't fit tries more spots and may sit over a grey dot, never a name.
  **Phones:** the brain runs edge to edge and tall, the box docks near the bottom, the pile is bigger,
  the hint says "Tap a department", the prototype tag hides. **Drag fix:** a dot no longer sticks to
  the cursor if the button is released off the canvas or the window loses focus. Once formed it is touchable: hover, drag (springs home), tap a
  thought to fire it. Tapping any department **flies into its page** (Marketing first, the other four 7 Dec). The box sits under the hub's label.
- **`marketing.html` (7 Dec; v3 after "very glitchy… answers not up to the mark"):** the product's
  own Marketing floor (product-next `/marketing`: same tokens, clay, Fraunces for Allya, Inter Tight
  for the interface). Left: Allya's chat over marketing's branch of the brain. Right: **Work**
  (Needs you / Running / Shipped), labelled as an example. Ask by chip, dot or typing (keyword
  rules; unknown → an honest "hand me your first task"; WhatsApp/X/TikTok → "not today").
  **Answers come from `Content/allya-messaging.md`**: live = LinkedIn, email (set up on the
  onboarding call), Meta ads (early); on the way = launches, search, Google ads, community; no
  WhatsApp; proof only from the proof bank (13 campaigns, 28 tasks, 85/15); price = ₹1,000/mo for
  initial customers + per job, first week free. Each answer = one serif line + numbered steps +
  status tag. **Glitch fixes:** a new question finishes the old answer instead of being ignored;
  each exchange scrolls into place once (no chasing the text); no sticky hover on touch; 100dvh
  shell; 16px input (no iOS zoom); fonts load before the page shows; brain labels placed clear of
  each other and the edges. Phones get Talk / Work tabs. **Back** → `index.html#brain`; `#hand`
  focuses the box. Older versions in the scratchpad (`marketing.v1/v2.bak.html`).
- **As smooth as the product (7 Dec, "if our website is shit and the product is smoother that does
  not make any sense"):** measured on a phone with the CPU slowed 4x, frames over 25 ms, real GPU.
  The formed brain went 79% → ~5% (the product sits at ~5%), the flood 35% → ~3%, the gathering
  55% → ~4%, the light 48% → ~2%, a full scroll of the film 43% → ~12%. How:
  - names are drawn once into one sheet and stamped each frame, placed ~6×/s instead of every frame;
  - page styles are written only when they change, and the box is measured only when it moves;
  - colours go in as hex + alpha (no fresh `rgba()` string per dot);
  - resting strands go out as one path per department;
  - **the flood's cards are WebGL** (`#cards`): one draw call from one texture, the darkening done
    in the shader, with the 2D canvas as the fallback;
  - the lime light is a scaled disc (no mask repainted every frame);
  - the red vignette is a page layer that only fades;
  - the box is painted up front.

  Tap Marketing → page went 2.7s → 1.7s on the slowed phone: the page and its fonts are prefetched
  once the brain forms, and the page crossfades in (`@view-transition`). The checks live in
  `tools/` (see its README); run them after any change.
- **One colour per department (7 Dec, "mixing all the colours looks funny like a joker"):** every
  thought wears its department's colour, on the home brain and on `marketing.html` (all clay).
- **`hiring.html`, `pr.html`, `sales.html`, `ops.html` (7 Dec, scheduled build):** the same floor as
  `marketing.html`, **generated from it** by `tools/make_depts.py`. That script holds each department's
  words, Work items and branch, and swaps in its colour from `GROUPS` (Hiring gold, PR violet,
  Sales teal, Ops blue; buttons take dark type on those). **Edit marketing.html's code, then
  rerun `python -I -X utf8 tools/make_depts.py`; never hand-edit the four generated pages.**
  **9 Dec: every department page scrolls now.** The first screen is still the app (the bar sticks to
  the top as dark glass, a 48px band at the bottom says "Everything Allya does for your …"); under it
  sit eight sections (what Allya runs, one job start to finish, example work, the check, your part,
  questions, price, the start box) and the footer. Their words live in `tools/dept_sections.py`, one
  block per department; `make_depts.py` writes marketing's into marketing.html between the
  `dept sections` markers, then each department's into its page. The styles are `.dx`-scoped in
  marketing.html (they copy sections.css's look without its class names, which clash with the app's);
  sections.js does the reveals and the start box. Check with `tools/test_dx.py`: the
  first screen ends exactly at the band, the phone's Talk/Work switch leaves the bar once the app
  scrolls away. (The note below on "live" labels is history: since 8 Dec nothing is labelled.) What each one
  calls live (from the canon, everything else "On the way"): Hiring = the hiring post on LinkedIn;
  PR = founder posts and announcements on LinkedIn; Sales = outreach and follow-up emails, set up on
  the onboarding call (you bring the list); Ops = decisions kept in the brain, and Google Calendar
  connects. Proof is only 13 campaigns / 28 tasks / 85-15, and the "Has anyone used it?" answer
  says plainly "not for hiring yet". Humans: "your hiring expert", "your PR expert", "our operator".
  The home ring's four branches were replaced to match (5 thoughts each, the last one red:
  "Approve the hiring post", "Approve the founder post", "Approve batch 3", "Confirm 3 decisions").
  PR's red one sits mid-branch so the box never hides it at 1280×720. With five pages, the
  prefetch hands them out one at a time when the main thread is idle.
  Checks: `tools/test_depts.py` (both sizes, chips, interrupt, typed questions, Approve, labels,
  fly-in and Back). Screenshots are in `preview/<department>/`. **`NEXT.md`** has the ranked list of what the homepage
  still needs (proposals only).
- **The top bar, the sections under the film, and About us (7 Dec, evening; the user picked direction
  B, "the product is the page", on the design board https://claude.ai/artifact/7PdGZZfrdH4nAo7nB8husZ):**
  - **`bar.css` + `bar.js`: one top bar on every page**: Home · What we do · Services · About us, and
    "Hand Allya your first task". Services opens the five department pages (built by `bar.js` from one
    list, with what's live in each). On phones it folds into a Menu button and a sheet. On the
    homepage it floats over the film and gets a floor of its own once the sections start; on a
    department page it sits in the app with the department named ("Services / ● Hiring"), and
    **Home is the old Back** (`#back`, to `index.html#brain`). "What we do" lands on the one-liner.
    The bar's task button goes to the film's box inside the film and to the box at the end after it.
  - **`sections.css` + `sections.js`: the seven sections under pane 2**, in the approved order:
    the five departments (`#services`: pick one and everything in the section changes, inside the
    work window and outside it: the name in its colour, Allya's line, Live now / On the way / Checked
    by, the "Open the floor" link, the window's title bar; step 3 further down follows the pick too; words are each
    department page's own overview answer) → "AI tells you what to do. Allya does it." → "Discuss it.
    Approve it. Allya does it." (five product pieces) → a person checks (85/15 + the PR expert's two
    changes) → proof (13 / 28 / 85-15 only) → ₹1,000 a month + pay per job, with the box → footer.
    Approve buttons work everywhere (the card says what happens next). Each section's entrance runs
    once as it comes into view; nothing runs per frame. `index.html#services-hiring` opens on Hiring.
  - **Past the film, the film stops drawing** (an IntersectionObserver parks it on its final frame),
    and a jump of more than two screens shows where you landed instead of fast-forwarding.
  - **`about.html`**: the outline proposed 7 Dec: why Allya exists (the 4 Dec problem statement over a
    "Week 4" list of the film's own tasks) → the one paragraph + where it started (Leadwisee) → who's
    building it (Sanshat and Ayush, real bios from the deck, initials, no photos or LinkedIn links
    yet) → how we work (the rules, and one PR job going through agent → expert → your yes) → ZeroTo10
    (partnership firm, Faridabad, email) → the box. **Words approved by the founder 8 Dec.**
  - The department pages got the bar through `marketing.html` + `make_depts.py` (no hand edits).
  - **Polish pass (7 Dec, late; the user: "it looks like a messy, irritating website… add some
    finishing touches"):** one system in `sections.css` for every section and About us: the product's
    own greys only (no warm/neutral mix), 8% hairlines, every value on the 4px grid, the same header
    in every section (heading left, one line of context right), windows with a title bar, colour only
    where it means something (lime = Allya / your yes, red = waiting on you, gold = a person checked,
    a department's colour only where it's named). Gone: the Services colour wash, the count-up, the
    steps rail, the "Prototype · site-film" tag, the lime founder monogram, the uppercase NEEDS YOU
    labels on the department pages. New: a segmented department switch (all five fit on a phone), a
    work window like the product's (Needs you / Running / Shipped with status marks), one stats panel,
    a plan card for the price, a centred close, a column footer; About us' ZeroTo10 part is a short
    strip. Resets in `sections.css` are `:where(.sx)` so a component's own colour always wins; the
    "shipped" chip is `.chip.yes` because the film owns `.lime`.
  - **8 Dec: colours and the clean look.** Outside the five department pages the site uses only black,
    white, red and lime (the menu, footer and homepage switch carry no department colours). Then
    "as clean as azimuthflow.vercel.app, but dark": a framed column (thin lines down both sides, a
    small + where each section line crosses them; hidden under 940px), a numbered label in Geist Mono
    on every section, one Fraunces italic phrase per headline (a second font link loads the italic
    and the mono), no heavy shadows, the proof figures in mono.
  - Check: `tools/sections_scroll.py` (scroll the sections on a slowed phone, and switch departments).
- **Content is hard-coded:** every answer on `marketing.html` is written in the file; no AI, no
  backend. The home brain's ring was first copied from the product demo's sample data
  (`product-api/data.py`); **every branch is now our own** and matches its department page.
- Colour rule: lime = Allya at work (thoughts, the button, hovered departments, frame 1's glow);
  red = waiting on you (overdue cards, the second half of the frame-1 line, breathing thoughts). No red wash.
- Frame 1's line (9 Dec, the founder: "put all 4"): four lines in `LINES`, in the small script right
  after `#line` in `index.html`; each visit picks one, never the last one this browser saw (kept in
  `localStorage` as `allya-line`, a number 0–3; random where storage is blocked). The HTML holds
  line 1 for anyone without scripts. Checks can force one with `window.__lineForce = 2` (init script);
  `window.__line` says which is showing.
- Logo: `assets/zeroto10-logo.png`, copied from `landing/public/company_logo.png`.
- Debug: `index.html?p=0.44` freezes a frame (0 = start, 1 = the box); in the console
  `__film.paint(0.44)`, `__film.live()`, `__film.named()` (labels drawn), `__film.replay()` (re-lands the pile), `__film.pile()`.
- Not decided yet: About us photos / LinkedIn links, what the box does on submit, the corners, the wordmark, the branding world,
  and whether the lime page carries words (the product's had status lines like "Building your brain…").
