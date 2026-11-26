document.documentElement.classList.add("js");

const menu = document.querySelector(".menu"), nav = document.getElementById("nav");
menu.addEventListener("click", () => menu.setAttribute("aria-expanded", nav.classList.toggle("open")));
document.addEventListener("keydown", e => {
  if (e.key === "Escape" && nav.classList.contains("open")) { nav.classList.remove("open"); menu.setAttribute("aria-expanded", "false"); menu.focus(); }
});

// Article search and category filter
const q = document.getElementById("q"), cat = document.getElementById("cat");
if (q) {
  const filter = () => {
    let shown = 0;
    document.querySelectorAll(".post").forEach(p => {
      p.hidden = !(p.textContent.toLowerCase().includes(q.value.trim().toLowerCase()) && (!cat.value || p.dataset.cat === cat.value));
      if (!p.hidden) shown++;
    });
    document.getElementById("none").hidden = shown > 0;
  };
  q.addEventListener("input", filter);
  cat.addEventListener("change", filter);
}

// Enquiry form: builds a message the visitor sends from their own app. Nothing is stored or posted.
const form = document.getElementById("enquiry");
if (form) {
  const wanted = new URLSearchParams(location.search).get("service");
  if (wanted) form.elements.service.value = wanted;
  if (form.elements.service.selectedIndex < 0) form.elements.service.selectedIndex = 0;
  const now = new Date();
  form.elements.date.min = new Date(now - now.getTimezoneOffset() * 60000).toISOString().slice(0, 10);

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
