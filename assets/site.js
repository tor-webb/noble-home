document.documentElement.classList.add("js");

const nav = document.getElementById("nav"), menus = document.querySelectorAll(".menu");
const setMenu = open => {
  nav.classList.toggle("open", open);
  menus.forEach(m => m.setAttribute("aria-expanded", open));
};
menus.forEach(m => m.addEventListener("click", () => setMenu(!nav.classList.contains("open"))));
document.addEventListener("keydown", e => { if (e.key === "Escape") setMenu(false); });

// Installable app: offline support and an install button where the browser offers it
if ("serviceWorker" in navigator) navigator.serviceWorker.register(new URL("../sw.js", document.currentScript.src))
  .then(() => navigator.serviceWorker.ready).then(() => caches.open("noble-v10")).then(c => c.addAll([...document.querySelectorAll('link[rel=stylesheet][href*="?v="], script[src*="?v="]')].map(el => el.href || el.src))).catch(() => {});
const install = document.querySelector(".install");
let prompt_;
addEventListener("beforeinstallprompt", e => {
  if (!install) return;
  e.preventDefault();
  prompt_ = e;
  install.hidden = false;
});
install?.addEventListener("click", () => { prompt_.prompt(); install.hidden = true; });

// Click-through panels with Back / Next
document.querySelectorAll(".pager").forEach(pager => {
  const panels = [...pager.querySelectorAll(":scope > .panel")];
  const el = (tag, cls, text) => Object.assign(document.createElement(tag), { className: cls, textContent: text || "" });
  const tabs = el("div", "tabs"), bar = el("div", "pbar");
  const back = el("button", "btn btn-line", "← Back"), count = el("span", "small"), next = el("button", "btn");
  back.type = next.type = "button";
  let at = 0;
  const show = i => {
    at = i;
    panels.forEach((p, n) => p.hidden = n !== i);
    [...tabs.children].forEach((t, n) => t.setAttribute("aria-current", n === i ? "step" : "false"));
    back.disabled = i === 0;
    count.textContent = `${i + 1} of ${panels.length}`;
    const last = i === panels.length - 1;
    next.hidden = last && !pager.dataset.next;
    next.textContent = last && pager.dataset.next ? `Next page: ${pager.dataset.nextLabel} →` : "Next →";
  };
  panels.forEach((p, n) => {
    const t = el("button", "tab", p.dataset.title);
    t.type = "button";
    t.addEventListener("click", () => show(n));
    tabs.append(t);
    p.show = () => show(n);
  });
  back.addEventListener("click", () => show(at - 1));
  next.addEventListener("click", () => at < panels.length - 1 ? show(at + 1) : (location.href = pager.dataset.next));
  if (panels.length > 1) { pager.prepend(tabs); bar.append(back, count, next); }
  else if (pager.dataset.next) bar.append(next);
  pager.append(bar);
  let x = null, y = 0;
  pager.addEventListener("touchstart", e => { x = e.target.closest("input,select,textarea,.tabs") ? null : e.touches[0].clientX; y = e.touches[0].clientY; }, { passive: true });
  pager.addEventListener("touchend", e => {
    if (x === null) return;
    const dx = e.changedTouches[0].clientX - x, dy = e.changedTouches[0].clientY - y;
    const to = at + (dx < 0 ? 1 : -1);
    if (Math.abs(dx) > 70 && Math.abs(dx) > 2 * Math.abs(dy) && panels[to]) show(to);
  });
  show(0);
});

// Article search, category filter and numbered pages
const q = document.getElementById("q"), cat = document.getElementById("cat");
if (q) {
  const nav = document.querySelector(".pages"), size = 3;
  let page = 0;
  const filter = () => {
    const posts = [...document.querySelectorAll(".paged .post")];
    const hits = posts.filter(p => p.textContent.toLowerCase().includes(q.value.trim().toLowerCase()) && (!cat.value || p.dataset.cat === cat.value));
    posts.forEach(p => p.hidden = !hits.slice(page * size, (page + 1) * size).includes(p));
    document.getElementById("none").hidden = hits.length > 0;
    const total = Math.ceil(hits.length / size);
    nav.hidden = total < 2;
    nav.replaceChildren(...Array.from({ length: total }, (_, i) => {
      const b = Object.assign(document.createElement("button"), { type: "button", className: "tab", textContent: `Page ${i + 1}` });
      b.setAttribute("aria-current", i === page ? "page" : "false");
      b.addEventListener("click", () => { page = i; filter(); });
      return b;
    }));
  };
  const reset = () => { page = 0; filter(); };
  q.addEventListener("input", reset);
  cat.addEventListener("change", reset);
  filter();
}

// Home page reviews: one at a time, moved with the arrow buttons
const slides = [...document.querySelectorAll(".rv-list figure")];
if (slides.length) {
  let at = 0;
  const show = i => { at = (i + slides.length) % slides.length; slides.forEach((f, n) => f.classList.toggle("off", n !== at)); };
  document.querySelectorAll(".rv").forEach(b => b.addEventListener("click", () => show(at + Number(b.dataset.step))));
  show(0);
}

// Contact page on phones: switch between the form and the direct contacts
const views = document.querySelectorAll("[data-view]");
if (views.length) {
  const view = v => {
    document.body.classList.toggle("view-wa", v === "wa");
    views.forEach(b => b.setAttribute("aria-current", b.dataset.view === v ? "page" : "false"));
  };
  views.forEach(b => b.addEventListener("click", () => view(b.dataset.view)));
  const fromHash = () => view(location.hash === "#whatsapp" ? "wa" : "form");
  addEventListener("hashchange", fromHash);
  fromHash();
}

// Enquiry form: builds a message the visitor sends from their own app. Nothing is stored or posted.
const form = document.getElementById("enquiry");
if (form) {
  const wanted = new URLSearchParams(location.search).get("service");
  if (wanted) form.elements.service.value = wanted;
  if (form.elements.service.selectedIndex < 0) form.elements.service.selectedIndex = 0;
  const now = new Date();
  form.elements.date.min = new Date(now - now.getTimezoneOffset() * 60000).toISOString().slice(0, 10);

  form.addEventListener("keydown", e => {
    const panel = e.target.closest(".panel");
    if (e.key === "Enter" && e.target.tagName === "INPUT" && panel && panel.nextElementSibling?.classList.contains("panel")) {
      e.preventDefault();
      panel.nextElementSibling.show();
    }
  });

  form.addEventListener("submit", e => {
    e.preventDefault();
    const err = document.getElementById("err"), status = document.getElementById("status");
    status.textContent = "";
    let first = null;
    [...form.querySelectorAll("input,select,textarea")].forEach(el => {
      const bad = !el.checkValidity() || (el.required && el.type !== "checkbox" && !el.value.trim());
      el.setAttribute("aria-invalid", bad);
      if (bad && !first) first = el;
    });
    err.hidden = !first;
    if (first) {
      err.textContent = "Please complete the highlighted fields (marked *), including consent. Preferred date cannot be in the past.";
      first.closest(".panel").show();
      first.focus();
      return;
    }
    const f = form.elements;
    const text = ["Hello Noble Homecare, I would like to enquire about a home visit.",
      `Name: ${f.name.value.trim()}`, `Preferred contact: ${f.method.value} (${f.contact.value.trim()})`,
      `Service: ${f.service.value}`, `Area: ${f.area.value.trim()}`,
      `Preferred date/time: ${f.date.value || "Any date"}, ${f.time.value}`,
      f.message.value.trim() && `Message: ${f.message.value.trim()}`,
      "I consent to being contacted about this enquiry."].filter(Boolean).join("\n");
    const to = e.submitter ? e.submitter.value : "email";
    location.href = to === "email"
      ? `mailto:${form.dataset.email}?subject=${encodeURIComponent("Home visit enquiry")}&body=${encodeURIComponent(text)}`
      : `https://wa.me/${to}?text=${encodeURIComponent(text)}`;
    status.textContent = "Almost done: press send in WhatsApp or your email app. Your enquiry has not been sent until you do.";
  });
}
