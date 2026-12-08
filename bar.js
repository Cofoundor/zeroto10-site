// The top bar's behaviour, on every page: the Services menu and the phone sheet.
// Both are built here from one list, so the five departments read the same everywhere.
// The bar's own links (Home, What we do, LinkedIn, Pricing, About us, the task button) are written in each page.
(() => {
  // iPhones only show a pressed state (:active) when the page listens for touches
  document.addEventListener("touchstart", () => {}, { passive: true });
  // Where sign-up, log-in and the legal pages live. One place: when the domain moves, change it here.
  // Any link on any page with data-link="signup" (or login, privacy, terms) gets its address from here.
  const LINKS = {
    signup: "https://victorious-bay-07bad2f00.7.azurestaticapps.net/signup",
    login: "https://victorious-bay-07bad2f00.7.azurestaticapps.net/login",
    privacy: "https://www.zeroto10.xyz/privacy/",
    terms: "https://www.zeroto10.xyz/terms/",
  };
  window.__links = LINKS;
  // Open one of these addresses from a script (the task boxes). On the site itself this is a normal
  // page change. Inside a frame (the claude.ai phone link) a script jump can't leave the frame, so it
  // clicks a plain link instead, which the frame does open.
  window.__go = (key) => {
    const url = LINKS[key] || LINKS.signup;
    if (window.top === window) { location.href = url; return; }
    const a = document.createElement("a");
    a.href = url; a.rel = "noopener"; a.style.display = "none";
    document.body.append(a); a.click(); a.remove();
  };
  for (const a of document.querySelectorAll("[data-link]")) if (LINKS[a.dataset.link]) a.href = LINKS[a.dataset.link];
  const bar = document.getElementById("bar");
  if (!bar) return;
  // the bar: a quiet "Log in" beside the sign-up button
  const ctaEl = bar.querySelector(".bar-cta");
  if (ctaEl && !bar.querySelector(".bar-login")) {
    const li = document.createElement("a");
    li.className = "bar-login"; li.href = LINKS.login; li.textContent = "Log in";
    ctaEl.before(li);
  }
  // [page, name, colour, r,g,b, what it covers]
  const DEPTS = [
    ["marketing", "Marketing", "#B96A4A", "185,106,74", "LinkedIn, email, ads, launches, search"],
    ["sales", "Sales", "#5fbfa8", "95,191,168", "Leads, outreach, follow-ups, your CRM"],
    ["hiring", "Hiring", "#d9a441", "217,164,65", "Hiring posts, sourcing, interviews, offers"],
    ["pr", "PR", "#a78bda", "167,139,218", "Founder posts, announcements, the press"],
    ["ops", "Ops", "#6f9fd8", "111,159,216", "Decisions, updates, money, your tools"],
  ];
  const onHome = !!document.getElementById("film");
  const home = onHome ? "" : "index.html";
  const here = location.pathname.split("/").pop() || "index.html";
  const mk = (tag, attrs, html) => { const e = document.createElement(tag); Object.assign(e, attrs || {}); if (html != null) e.innerHTML = html; return e; };
  const deptLink = ([id, name, c, rgb, what], cls) => {
    const a = mk("a", { href: id + ".html", className: cls || "" });
    if (here === id + ".html") a.setAttribute("aria-current", "page");
    return a;
  };

  // ---------------- Services menu ----------------
  const btn = bar.querySelector(".bar-svc-btn");
  const wrap = btn && btn.parentElement;
  let menu = null, open = false, closeT = 0, hoverAt = 0;
  if (btn) {
    menu = mk("div", { className: "bar-menu", id: "svcMenu" });
    menu.setAttribute("role", "menu");
    for (const d of DEPTS) {
      const a = deptLink(d);
      a.setAttribute("role", "menuitem");
      a.innerHTML = `<span><strong>${d[1]}</strong><small>${d[4]}</small></span>`;
      menu.append(a);
    }
    const all = mk("a", { href: home + "#services", className: "bar-all" }, "<span>All five, side by side</span><span aria-hidden=\"true\">→</span>");
    all.setAttribute("role", "menuitem");
    menu.append(all);
    wrap.append(menu);
    btn.setAttribute("aria-controls", "svcMenu");
    btn.setAttribute("aria-haspopup", "true");
  }
  function setMenu(on) {
    if (!menu) return;
    clearTimeout(closeT);
    if (on === open) return;
    open = on;
    btn.setAttribute("aria-expanded", String(on));
    menu.classList.toggle("open", on);
  }
  if (btn) {
    btn.addEventListener("click", () => {
      // a mouse that just opened it by hovering shouldn't close it again with the same click
      if (open && performance.now() - hoverAt < 450) return;
      setMenu(!open);
    });
    wrap.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse" && !open) { hoverAt = performance.now(); setMenu(true); } else clearTimeout(closeT); });
    wrap.addEventListener("pointerleave", (e) => { if (e.pointerType === "mouse") closeT = setTimeout(() => setMenu(false), 220); });
    document.addEventListener("pointerdown", (e) => { if (open && !wrap.contains(e.target)) setMenu(false); });
    menu.addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });
    wrap.addEventListener("focusout", (e) => { if (!wrap.contains(e.relatedTarget)) setMenu(false); });
    menu.addEventListener("keydown", (e) => {
      const items = [...menu.querySelectorAll("a")], i = items.indexOf(document.activeElement);
      if (e.key === "ArrowDown") { e.preventDefault(); items[(i + 1) % items.length].focus(); }
      if (e.key === "ArrowUp") { e.preventDefault(); items[(i - 1 + items.length) % items.length].focus(); }
    });
    btn.addEventListener("keydown", (e) => { if (e.key === "ArrowDown") { e.preventDefault(); setMenu(true); menu.querySelector("a").focus(); } });
  }

  // ---------------- the phone sheet ----------------
  const mbtn = bar.querySelector(".bar-menu-btn");
  let sheet = null;
  function buildSheet() {
    sheet = mk("div", { className: "sheet", id: "sheet" });
    sheet.setAttribute("role", "dialog"); sheet.setAttribute("aria-modal", "true"); sheet.setAttribute("aria-label", "Menu");
    const logo = bar.querySelector(".bar-logo");
    const top = mk("div", { className: "sheet-top" });
    const home2 = mk("a", { href: logo.getAttribute("href") }, '<img src="assets/zeroto10-logo.png" alt="ZeroTo10" />');
    const close = mk("button", { type: "button", className: "sheet-close" }, '<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M2 2l10 10M12 2 2 12" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>');
    close.setAttribute("aria-label", "Close menu");
    top.append(home2, close);
    const nav = mk("nav"); nav.setAttribute("aria-label", "Main");
    const links = [...bar.querySelectorAll(".bar-nav > a")];
    const big = (a) => { const b = mk("a", { href: a.getAttribute("href"), className: "big" }, a.textContent); if (a.getAttribute("aria-current")) b.setAttribute("aria-current", "page"); return b; };
    // Home and What we do, then Services opened out, then LinkedIn, Pricing and About us
    for (const a of links.slice(0, 2)) nav.append(big(a));
    nav.append(mk("a", { href: home + "#services", className: "big" }, "Services"));
    const svc = mk("div", { className: "sheet-svc" });
    for (const d of DEPTS) { const a = deptLink(d); a.textContent = d[1]; svc.append(a); }
    nav.append(svc);
    for (const a of links.slice(2)) nav.append(big(a));
    const cta = bar.querySelector(".bar-cta");
    const go = mk("a", { href: cta.getAttribute("href"), className: "sheet-cta" }, cta.textContent);
    const login = mk("a", { href: LINKS.login, className: "sheet-login" }, "Already have an account? <b>Log in</b>");
    sheet.append(top, nav, go, login);
    document.body.append(sheet);
    sheet.addEventListener("click", (e) => { if (e.target.closest("a, .sheet-close")) setSheet(false); });
  }
  function setSheet(on) {
    if (on && !sheet) buildSheet();
    if (!sheet) return;
    sheet.classList.toggle("open", on);
    if (mbtn) mbtn.setAttribute("aria-expanded", String(on));
    document.documentElement.classList.toggle("sheet-on", on);
    if (on) sheet.querySelector(".sheet-close").focus({ preventScroll: true });
    else if (mbtn && document.activeElement && sheet.contains(document.activeElement)) mbtn.focus({ preventScroll: true });
  }
  if (mbtn) { mbtn.setAttribute("aria-controls", "sheet"); mbtn.addEventListener("click", () => setSheet(true)); }
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") { if (open) { setMenu(false); btn.focus(); } if (sheet && sheet.classList.contains("open")) setSheet(false); } });
  window.__bar = { menu: setMenu, sheet: setSheet };
})();
