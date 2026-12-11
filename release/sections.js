// The sections under the film, and About us. Nothing here runs per frame: the department switch
// and the Approve buttons act on a tap, and each section's entrance runs once, when it first comes
// into view. Words for each department are its own page's overview answer (tools/make_depts.py),
// so the homepage and the department pages say the same thing.
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);

  // ---------------- 1 · the five departments ----------------
  const D = {
    marketing: { name: "Marketing",
      lead: "I plan, write and publish your marketing, from LinkedIn and email to ads, launches and search.",
      does: "LinkedIn posts in your voice, email campaigns, Meta and Google ads, launches, search and community, all planned from your company’s brain.",
      check: "Our operator checks what matters, and nothing goes out without your yes.",
      doing: "is writing Tuesday’s LinkedIn post",
      needs: { title: "Tuesday’s LinkedIn post", meta: "agent · written from last week’s launch", after: "Approved · goes out Tuesday at 9:00" },
      running: [["LinkedIn campaign: 3 posts this week", "agent · 1 of 3 published"], ["Welcome email for new sign-ups", "our operator checks it before it reaches you"]],
      shipped: [["LinkedIn post published", "agent · Monday 9:10am"]] },
    sales: { name: "Sales",
      lead: "I find the people who should hear from you, write to them, follow up and keep track of every deal.",
      does: "Lead lists, outreach and follow-up emails, your CRM kept up to date, call notes, proposals and renewals.",
      check: "Our operator checks what matters, and nobody hears from you without your yes.",
      doing: "is writing outreach batch 3",
      needs: { title: "Outreach batch 3", meta: "agent · each email waits for your yes", after: "Approved · batch 3 sends tomorrow morning" },
      running: [["Follow-ups for batch 2: 11 haven’t replied", "agent · each one waits for your yes"], ["Lead list: 60 companies like your best customer", "our operator checks it"]],
      shipped: [["Batch 2 sent: 40 emails, 6 replies so far", "agent · replies saved to your brain"]] },
    hiring: { name: "Hiring",
      lead: "I run your hiring, from the first post to a new hire’s first week.",
      does: "The hiring post and the job description, finding people, screening, booking interviews, offers and a new hire’s first week.",
      check: "Your hiring expert checks what matters, and nobody is contacted without your yes.",
      doing: "is writing your hiring post",
      needs: { title: "Your hiring post", meta: "agent · ready for LinkedIn", after: "Approved · goes out on LinkedIn today" },
      running: [["Job description: sales lead", "your hiring expert checks it"], ["12 applications sorted against the role", "agent · shortlist with reasons"]],
      shipped: [["Hiring post published on LinkedIn", "agent · Thursday 10:05am"]] },
    pr: { name: "PR",
      lead: "I get your company talked about: founder posts, announcements and the press.",
      does: "Posts in your name, announcements, story angles, a media list, pitches to reporters, coverage tracking and a press kit.",
      check: "Your PR expert checks anything that goes to a reporter, and nothing goes out without your yes.",
      doing: "is writing Thursday’s founder post",
      needs: { title: "Thursday’s founder post", meta: "agent · checked by your PR expert", after: "Approved · goes out Thursday at 8:30" },
      running: [["Pitches for 3 reporters who cover your market", "your PR expert checks them"], ["4 story angles from this month", "agent · waiting for your pick"]],
      shipped: [["Founder post published on LinkedIn", "agent · Monday 8:40am"]] },
    ops: { name: "Ops",
      lead: "I keep the company running: decisions, updates, money and the tools you pay for.",
      does: "Decisions kept in your company’s brain, weekly and investor updates, invoices and spend, playbooks and your calendar.",
      check: "Our operator checks what matters, and nothing goes out without your yes.",
      doing: "is saving 3 decisions to your brain",
      needs: { title: "3 decisions to confirm", meta: "agent · saved to your brain once you say yes", after: "Confirmed · every agent now works from them" },
      running: [["December investor update", "our operator checks the numbers"], ["Weekly update: what shipped, what’s stuck", "agent · from your brain"]],
      shipped: [["New pricing decision saved to your brain", "agent · every draft now follows it"]] },
  };
  const ORDER = ["marketing", "sales", "hiring", "pr", "ops"];
  const svc = $("#services");
  let cur = null;

  function approveBtn(label) {
    return `<button type="button" class="approve" data-approve>${label || "Approve"}</button>`;
  }
  const TICK = '<svg width="10" height="10" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 6.2 5 8.6l4.5-5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  function row(done) {
    return ([title, meta]) =>
      `<div class="wrow"><i class="st ${done ? "done" : "run"}" aria-hidden="true">${done ? TICK : ""}</i>` +
      `<span class="t"><b>${esc(title)}</b><small>${esc(meta)}</small></span></div>`;
  }
  function pick(k, first) {
    if (!svc || k === cur || !D[k]) return;
    cur = k;
    const d = D[k];
    for (const t of svc.querySelectorAll(".dtab")) {
      const on = t.dataset.k === k;
      t.setAttribute("aria-selected", String(on)); t.tabIndex = on ? 0 : -1;
    }
    // outside the window: what Allya does for this department
    $("#dName").textContent = d.name;
    $("#dLead").textContent = d.lead;
    $("#dDoes").textContent = d.does;
    $("#dCheck").textContent = d.check;
    // the way to its own page: beside the tabs, and again under the words
    for (const fl of [$("#dOpen"), $("#dFloor")]) {
      if (!fl) continue;
      fl.href = k + ".html";
      fl.firstChild.textContent = `Open the ${d.name} page `;
    }
    // inside the window: its work
    $("#wName").textContent = d.name;
    $("#wBody").innerHTML =
      `<div class="wgroup"><p class="wlabel needs">Needs you<span class="n">1</span></p>` +
      `<div class="wneed" data-after="${esc(d.needs.after)}"><span class="t"><b>${esc(d.needs.title)}</b><small data-after-text>${esc(d.needs.meta)}</small></span>${approveBtn(k === "ops" ? "Confirm" : "")}</div></div>` +
      `<div class="wgroup"><p class="wlabel">Running<span class="n">${d.running.length}</span></p>${d.running.map(row(false)).join("")}</div>` +
      `<div class="wgroup"><p class="wlabel">Shipped<span class="n">${d.shipped.length}</span></p>${d.shipped.map(row(true)).join("")}</div>`;
    // further down the page, "Specialists do it" follows the pick
    const doing = $("#doing");
    if (doing) doing.innerHTML = `<b>${d.name}</b> ${esc(d.doing)}`;
    if (!first && !reduce) for (const el of [$("#dInfo"), $("#wBody")]) { el.classList.remove("swap"); void el.offsetWidth; el.classList.add("swap"); }
  }
  if (svc) {
    const tabs = [...svc.querySelectorAll(".dtab")];
    for (const t of tabs) {
      t.addEventListener("click", () => pick(t.dataset.k));
      t.addEventListener("keydown", (e) => {
        const i = tabs.indexOf(t);
        const j = e.key === "ArrowRight" ? i + 1 : e.key === "ArrowLeft" ? i - 1 : e.key === "Home" ? 0 : e.key === "End" ? tabs.length - 1 : null;
        if (j === null) return;
        e.preventDefault();
        const n = tabs[(j + tabs.length) % tabs.length];
        n.focus(); pick(n.dataset.k);
      });
    }
    // a link like index.html#services-hiring opens on that department
    const m = /^#services-(\w+)$/.exec(location.hash);
    pick(m && D[m[1]] ? m[1] : "marketing", true);
  }

  // ---------------- Approve, wherever it appears ----------------
  // A tap does what it would in the product: the card says what happens next.
  document.addEventListener("click", (e) => {
    const b = e.target.closest && e.target.closest("[data-approve]");
    if (!b || b.classList.contains("done")) return;
    const card = b.closest("[data-after]");
    const word = b.textContent.trim() === "Confirm" ? "Confirmed" : "Approved";
    b.classList.add("done");
    b.innerHTML = '<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 6.2 5 8.6l4.5-5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>' + word;
    if (card) {
      card.classList.add("ok");
      const small = card.querySelector("[data-after-text]") || card.querySelector("small");
      if (small) small.textContent = card.dataset.after;
      if (card.hasAttribute("data-feed")) postIt(card);
    }
  });
  // ...and the reactions add up: each number climbs, fast then slowing, the icons pop in turn
  function countUp(card) {
    const nums = card.querySelectorAll(".t-feed-stats b[data-to]");
    if (reduce) { for (const n of nums) n.textContent = n.dataset.to; return; }
    card.querySelectorAll(".t-rx i").forEach((ic, i) => setTimeout(() => ic.classList.add("pop"), 250 + i * 220));
    const t0 = performance.now() + 300, dur = 2600;
    const tick = (now) => {
      const k = Math.max(0, Math.min(1, (now - t0) / dur)), e = 1 - Math.pow(1 - k, 3);
      for (const n of nums) n.textContent = String(Math.round(+n.dataset.to * e));
      if (k < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }
  // The homepage's example post: once approved it goes out, and shows as it looks in the feed.
  function postIt(card) {
    const note = card.querySelector(".t-feed-note");
    const show = () => {
      card.classList.remove("posting"); card.classList.add("posted");
      for (const n of card.querySelectorAll(".t-feed-head, .t-feed-foot")) n.removeAttribute("aria-hidden");
      if (note) note.textContent = "Example. How it does is saved to your brain.";
      countUp(card);
    };
    if (reduce) { show(); return; }
    setTimeout(() => { card.classList.add("posting"); if (note) note.textContent = "Posting to LinkedIn…"; }, 500);
    setTimeout(show, 1900);
  }

  // ---------------- each section's entrance, once ----------------
  // Nothing waits on this script to be seen: the hidden start (.rv-js) is switched on here, and where
  // an entrance can't play (reduced motion, no observer, a page opened in the background) it all shows.
  const seen = document.querySelectorAll(".rv, [data-on]");
  const showAll = () => { for (const el of seen) el.classList.add("on"); };
  if (reduce || !("IntersectionObserver" in window) || document.visibilityState === "hidden") {
    showAll();
  } else {
    const io = new IntersectionObserver((entries) => {
      for (const en of entries) {
        if (!en.isIntersecting) continue;
        en.target.classList.add("on");
        io.unobserve(en.target);
      }
    }, { rootMargin: "0px 0px -12% 0px", threshold: 0.12 });
    for (const el of seen) io.observe(el);
    // a safety net, checked once scrolling pauses (never per frame): anything on screen or above it
    // shows even if the observer never reported it
    let guardT = 0;
    const guard = () => {
      clearTimeout(guardT);
      guardT = setTimeout(() => {
        let left = 0;
        for (const el of seen) {
          if (el.classList.contains("on")) continue;
          if (el.getBoundingClientRect().top < innerHeight) el.classList.add("on"); else left++;
        }
        if (!left) removeEventListener("scroll", guard);
      }, 700);
    };
    addEventListener("scroll", guard, { passive: true });
    document.addEventListener("visibilitychange", () => { if (document.visibilityState === "hidden") showAll(); });
  }
  document.documentElement.classList.add("rv-js");

  // ---------------- the box at the end ----------------
  // handing Allya a task starts with an account, so the box opens sign-up (address in bar.js)
  const form = $("#startForm");
  if (form) form.addEventListener("submit", (e) => {
    e.preventDefault();
    $("#startNote").textContent = "Opening sign-up…";
    if (window.__go) window.__go("signup"); else location.href = "https://victorious-bay-07bad2f00.7.azurestaticapps.net/signup";
  });
  window.__sections = { pick, cur: () => cur };
})();
