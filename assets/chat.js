const DATA = {"email": "homecaresolutionsnoble@gmail.com", "faqs": [["How do I book a visit?", "Send an enquiry from the Book a Visit page, or message either of our WhatsApp contacts. We will discuss your needs before confirming anything."], ["Which areas do you serve?", "We serve clients in Nairobi, Kenya. Tell us your general location and we will confirm whether we can reach you."], ["What happens on a visit?", "It depends on the service and the care plan. Each service page describes what a visit may involve."], ["How should I prepare?", "Have discharge notes, prescriptions and your medicine list ready, and a clean, quiet space."], ["How much does it cost?", "Cost depends on the service, visit frequency and location. Ask for a quotation before booking."], ["Is every service suitable for everyone?", "No. We assess each request and may advise a clinic or hospital instead."], ["Is there follow-up?", "Follow-up is agreed as part of your care plan."], ["How is my information handled?", "See our Privacy Policy. Please do not send detailed medical records through the website."], ["What about emergencies?", "We are not an emergency service. Call 999 or 112, or go to the nearest hospital."]], "contacts": [{"name": "Kagure Njagi", "phone": "0748404461", "intl": "254748404461"}, {"name": "Pasquelina Wambui", "phone": "0795099966", "intl": "254795099966"}], "services": [{"name": "Post-Delivery Care and Support", "summary": "Supportive care at home for mother and newborn.", "url": "services/post-delivery-care.html", "match": "deliver|birth|postpartum|newborn|baby|new (mother|mum|mom)|matern|breastfe|c-?section"}, {"name": "Post-Surgery Care", "summary": "Recovery support, monitoring and care coordination at home.", "url": "services/post-surgery-care.html", "match": "surg|operation|discharg"}, {"name": "Wound Care and Dressing", "summary": "Wound assessment and dressing changes within professional protocols.", "url": "services/wound-care-and-dressing.html", "match": "wound|dressing|ulcer|bed ?sore"}, {"name": "Blood Pressure Check", "summary": "Measurement, documentation and escalation of concerning readings.", "url": "services/blood-pressure-checks.html", "match": "pressure|hypertens|\\bbp\\b"}, {"name": "Elderly Care and Home Support", "summary": "Respectful assistance, routine support and family communication.", "url": "services/elderly-care-and-home-support.html", "match": "elder|\\bold(er)?\\b|\\baged\\b|senior|parent|grand"}, {"name": "Colostomy Care", "summary": "Stoma care support and education for you and your family.", "url": "services/colostomy-care.html", "match": "colostom|stoma"}, {"name": "Administration of Prescribed Injections", "summary": "Prescribed injections given at home by qualified personnel.", "url": "services/injection-administration.html", "match": "inject|\\biv\\b|drip|jab"}, {"name": "Blood Sugar Check", "summary": "Glucose monitoring, recording and escalation.", "url": "services/blood-sugar-checks.html", "match": "sugar|glucose|diabet"}, {"name": "Nasogastric Tube Feeding", "summary": "Tube feeding support following assessment and a prescribed plan.", "url": "services/nasogastric-tube-feeding.html", "match": "nasogastric|\\bng\\b|tube|feeding"}]};
// "Ask us" helper. Answers come only from DATA (built from content.py). It runs in the browser: nothing is sent or stored.
(() => {
  const base = new URL("..", document.currentScript.src).href;
  const el = (tag, props = {}, ...kids) => { const n = Object.assign(document.createElement(tag), props); n.append(...kids); return n; };
  const link = (text, href) => el("a", { textContent: text, href: /^(https?|tel|mailto):/.test(href) ? href : base + href });
  const whatsapp = () => DATA.contacts.map(c => link(`WhatsApp ${c.name.split(" ")[0]}`, `https://wa.me/${c.intl}`));
  const emergency = () => [link("Call 999", "tel:999"), link("Call 112", "tel:112")];
  const book = () => link("Book a visit", "contact.html");
  const faq = n => DATA.faqs[n][1];

  const URGENT = /emergenc|dharura|(can.?t|cannot|not|difficulty|trouble|hard to|struggling to) *breath|chest pain|unconscious|not (waking|responding)|faint|collaps|(severe|heavy|a lot of|too much).{0,12}bleed|bleed\w*.{0,12}(heavily|a lot|won.?t stop)|stroke|seizure|convuls|overdose|poison|suicid|kill (myself|himself|herself)|end my life|choking/;
  const ADVICE = /pain|fever|bleed|swell|swollen|pus\b|smell|dizz|vomit|infect|dose|dosage|diagnos|symptom|should i (take|stop|give)|is (it|this) normal|(sugar|pressure|reading) is|headache|rash|cough|diarr/;
  const TOPICS = [
    [/cost|price|pricing|charge|\bfees?\b|how much|\bpay|\brates?\b|quot|mpesa|m-pesa|insurance|nhif|\bsha\b/, () => [faq(4), whatsapp()]],
    [/\barea|where|location|located|nairobi|come to|reach|cover|mombasa|kisumu|nakuru|kiambu/, () => [faq(1), whatsapp()]],
    [/hour|open|time|night|weekend|sunday|24|availab/, () => ["Please ask our team which days and times are available.", whatsapp()]],
    [/book|appointment|schedul|arrange|request|hire|get started/, () => [faq(0), [book(), ...whatsapp()]]],
    [/prepar|ready|before (the|a) visit/, () => [faq(3), [link("How it works", "how-it-works.html")]]],
    [/what happens|how (does|do) (it|you) work|process|steps/, () => [faq(2), [link("How it works", "how-it-works.html")]]],
    [/follow.?up/, () => [faq(6), [book()]]],
    [/privacy|my (data|information)|confidential/, () => [faq(7), [link("Privacy Policy", "privacy.html")]]],
    [/contact|phone|number|call|whatsapp|email|talk|speak|human|person/, () => [`Email ${DATA.email}, or message ${DATA.contacts.map(c => `${c.name} (${c.phone})`).join(" or ")}.`, whatsapp()]],
    [/service|what do you (do|offer)|help with|offer/, () => ["We offer: " + DATA.services.map(s => s.name).join(", ") + ".", [link("See all services", "services/index.html")]]],
    [/^(hi|hello|hey|habari|jambo|sasa|good (morning|afternoon|evening))\b/, () => ["Hello! Ask me about our services, booking, costs or the areas we serve.", []]],
    [/thank|asante/, () => ["You're welcome.", []]],
  ];

  function answer(question) {
    const q = question.toLowerCase();
    if (URGENT.test(q)) return ["This may be an emergency. Call 999 or 112 now, or go to the nearest hospital. We are not an emergency service. If you can, ask someone nearby to stay with you.", emergency()];
    const found = DATA.services.filter(s => new RegExp(s.match).test(q));
    const pages = found.map(s => link(s.name, s.url));
    if (ADVICE.test(q)) return ["I can't give medical advice. Please speak to your doctor, nurse or clinic. If it is severe or getting worse, call 999 or 112 or go to hospital.", [...emergency(), ...pages, ...whatsapp()]];
    const topic = TOPICS.find(t => t[0].test(q));
    // "How much is wound care?" gets the price answer plus a link to that service
    if (found.length && (!topic || /service|help with|offer/.test(topic[0].source))) return [found.map(s => `${s.name}: ${s.summary}`).join(" "), [...pages, book()]];
    if (topic) { const [text, links] = topic[1](); return [text, [...pages, ...links]]; }
    return ["I'm not sure about that one. Our team can answer you on WhatsApp.", whatsapp()];
  }

  const log = el("div", { className: "chat-log" });
  log.setAttribute("aria-live", "polite");
  const say = (text, who, links = []) => {
    const bubble = el("div", { className: `chat-msg ${who}` }, el("p", { textContent: text }));
    if (links.length) bubble.append(el("div", { className: "chat-links" }, ...links));
    log.append(bubble);
    log.scrollTop = who === "me" ? log.scrollHeight : bubble.offsetTop - log.offsetTop - 8;
  };
  const ask = q => { say(q, "me"); const [text, links] = answer(q); say(text, "bot", links); };

  const input = el("input", { type: "text", maxLength: 200, placeholder: "Type your question", autocomplete: "off" });
  input.setAttribute("aria-label", "Your question");
  const form = el("form", {}, input, el("button", { className: "btn", textContent: "Send" }));
  form.addEventListener("submit", e => { e.preventDefault(); const q = input.value.trim(); if (q) ask(q); input.value = ""; });
  const quick = el("div", { className: "chat-quick" }, ...["What services do you offer?", "How do I book?", "How much does it cost?", "Which areas do you serve?"]
    .map(q => el("button", { type: "button", textContent: q, onclick: () => ask(q) })));
  const close = el("button", { type: "button", className: "chat-close", textContent: "×" });
  close.setAttribute("aria-label", "Close");
  const panel = el("div", { className: "chat", hidden: true },
    el("div", { className: "chat-head" }, el("div", {}, el("b", { textContent: "Noble Helper" }), el("small", { textContent: "Automatic answers, not medical advice" })), close),
    log, quick, form, el("p", { className: "chat-note", textContent: "Emergency? Call 999 or 112. Please don't type private health details." }));
  panel.setAttribute("role", "dialog");
  panel.setAttribute("aria-label", "Ask Noble Homecare");

  const opener = el("button", { type: "button", className: "chat-open", innerHTML: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h16v12H10l-6 5Z"/><path d="M8 10h.01M12 10h.01M16 10h.01" stroke-linecap="round" stroke-width="3"/></svg><span>Ask us</span>' });
  const toggle = open => {
    panel.hidden = !open;
    opener.setAttribute("aria-expanded", open);
    if (open && !log.children.length) say("Hello! I can answer simple questions about our services.", "bot");
    // don't pop up the phone keyboard until the visitor taps the box
    if (open) (matchMedia("(pointer:fine)").matches ? input : close).focus(); else opener.focus();
  };
  opener.setAttribute("aria-expanded", "false");
  opener.addEventListener("click", () => toggle(panel.hidden));
  close.addEventListener("click", () => toggle(false));
  document.addEventListener("keydown", e => { if (e.key === "Escape" && !panel.hidden) toggle(false); });
  document.body.append(opener, panel);
})();
