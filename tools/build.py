"""Generates the static site into the repository root. Usage: python3 tools/build.py"""
from html import escape as e
from pathlib import Path
from urllib.parse import quote
from PIL import Image
from content import *

ROOT = Path(__file__).resolve().parent.parent
pages = []


def wa(number, msg="Hello Noble Homecare, I would like to ask about your services."):
    return f"https://wa.me/{number}?text={quote(msg)}"


def img(name, alt, cls="", lazy=True, base=""):
    w, h = Image.open(ROOT / "assets/img" / f"{name}.webp").size
    extra = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return f'<img src="{base}assets/img/{name}.webp" alt="{e(alt)}" width="{w}" height="{h}" class="{cls}"{extra}>'


def ul(items, cls=""):
    return f'<ul class="{cls}">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


def faq_list(items):
    return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in items)


def channel(base):
    if WHATSAPP_CHANNEL_URL:
        return f'<a class="btn" href="{e(WHATSAPP_CHANNEL_URL)}" rel="noopener">Join Our WhatsApp Channel</a>'
    return '<span class="btn btn-off">WhatsApp Channel: coming soon</span>'


def cta(base, service=""):
    msg = f"Hello Noble Homecare, I would like to ask about {service}." if service else "Hello Noble Homecare, I would like to book a home visit."
    q = f"?service={quote(service)}" if service else ""
    buttons = "".join(f'<a class="btn btn-light" href="{wa(n, msg)}" rel="noopener">WhatsApp {e(p.split()[0])}</a>' for p, _, n in CONTACTS)
    return f'''<section class="cta"><div class="wrap"><h2>Ready to talk about care at home?</h2>
<p>Tell us what you need. We will discuss it with you before anything is booked.</p>
<div class="row center"><a class="btn" href="{base}contact.html{q}">Book a Visit</a>{buttons}</div></div></section>'''


def card_service(s, base=""):
    return f'<a class="card" href="{base}services/{s[0]}.html">{img(s[2], s[3], base=base)}<div><h3>{e(s[1])}</h3><p>{e(s[4])}</p><span class="more">Learn more →</span></div></a>'


def card_article(a, base=""):
    return f'<a class="card post" data-cat="{e(a[2])}" href="{base}insights/{a[0]}.html">{img(a[3], "", base=base)}<div><span class="tag">{e(a[2])}</span><h3>{e(a[1])}</h3><p>{e(a[4])}</p><span class="more">Read article →</span></div></a>'


def testimonials():
    if TESTIMONIALS:
        return '<div class="grid">' + "".join(f'<figure class="quote"><blockquote>{e(t["text"])}</blockquote><figcaption>{e(t["name"])}</figcaption></figure>' for t in TESTIMONIALS) + "</div>"
    msg = "Hello Noble Homecare, I would like to share feedback about my care."
    return f'<div class="note center"><p>Client feedback will appear here once it has been approved for publication.</p><p>Have we cared for you or your family? <a href="{wa(CONTACTS[0][2], msg)}">Share your experience</a>.</p></div>'


STEPS = [("💬", "Enquiry", "Message us or send the form."), ("📋", "Screening and assessment", "We learn about your needs and assess as appropriate."),
         ("📝", "Care plan and quotation", "We agree what support looks like and the cost."), ("🏠", "Home visit", "Care is provided and documented."),
         ("🔁", "Follow-up", "We review progress and next steps.")]


def steps():
    return '<ol class="steps">' + "".join(f'<li><span aria-hidden="true">{i}</span><h3>{t}</h3><p>{d}</p></li>' for i, t, d in STEPS) + "</ol>"


NAV = [("index.html", "Home"), ("services/index.html", "Services"), ("about.html", "About"), ("how-it-works.html", "How It Works"),
       ("insights/index.html", "Health Insights"), ("testimonials.html", "Testimonials"), ("faqs.html", "FAQs"), ("contact.html", "Contact")]


def page(path, title, desc, body, noindex=False, root_relative=False):
    depth = path.count("/")
    base = "/" + SITE_URL.split("/", 3)[3] if root_relative else "../" * depth
    section = path.split("/")[0] + "/index.html" if depth else path
    nav = "".join(f'<li><a href="{base}{h}"{" aria-current=page" if h == section else ""}>{t}</a></li>' for h, t in NAV)
    top = " | ".join(f'<a href="{wa(n)}">{num} – {e(p)}</a>' for p, num, n in CONTACTS)
    url = SITE_URL + ("" if path == "index.html" else path.removesuffix("index.html"))
    brand = f'<a class="brand" href="{base}index.html"><img src="{base}assets/img/logo.png" alt="" width="64" height="52"><span><b>Noble</b><b>Homecare Solutions</b><i>{TAGLINE}</i></span></a>'
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | {NAME}</title>
<meta name="description" content="{e(desc)}">{robots}
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)} | {NAME}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE_URL}assets/img/hero.webp">
<link rel="icon" href="{base}assets/img/logo.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{base}assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><a href="mailto:{EMAIL}">{EMAIL}</a><span>WhatsApp: {top}</span></div></div>
<header><div class="wrap">{brand}
<button class="menu" aria-expanded="false" aria-controls="nav">☰ Menu</button>
<nav id="nav" aria-label="Main"><ul>{nav}</ul><a class="btn" href="{base}contact.html">Book a Visit</a></nav></div></header>
<main id="main">
{body.replace("{B}", base)}
</main>
<footer><div class="wrap cols">
<div>{brand}<p>Care at home in Nairobi, Kenya.</p>{channel(base)}</div>
<div><h2>Explore</h2><ul>{"".join(f'<li><a href="{base}{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
<div><h2>Contact</h2><ul>{"".join(f'<li><a href="{wa(n)}">{num} – {e(p)}</a></li>' for p, num, n in CONTACTS)}<li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
<div><h2>Important</h2><ul><li><a href="{base}privacy.html">Privacy Policy</a></li><li><a href="{base}terms.html">Terms &amp; Disclaimer</a></li></ul>
<p>Not an emergency service. In an emergency call <a href="tel:999">999</a> or <a href="tel:112">112</a>, or go to the nearest hospital.</p></div>
</div><p class="copy">© 2026 {NAME}. All rights reserved.</p></footer>
<div class="mobile-cta"><a class="btn" href="{base}contact.html">Book a Visit</a><a class="btn btn-wa" href="{base}contact.html#whatsapp">WhatsApp</a></div>
<script src="{base}assets/site.js" defer></script>
</body>
</html>
'''
    f = ROOT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding="utf-8")
    if not noindex:
        pages.append(url)


def head(title, intro, crumb=""):
    return f'<section class="pagehead"><div class="wrap">{crumb}<h1>{e(title)}</h1><p>{e(intro)}</p></div></section>'


def sec(inner, title="", tint=False, narrow=False):
    h = f"<h2>{title}</h2>" if title else ""
    return f'<section class="{"tint" if tint else ""}"><div class="wrap{" narrow" if narrow else ""}">{h}{inner}</div></section>'


# ---------- Home ----------
home = f'''<section class="hero"><div class="wrap split">
<div><h1>Professional Homecare Services in <em>Nairobi, Kenya</em></h1><p class="lead">Compassionate, attentive care, right at your home.</p>
{ul(["Post-surgery and post-delivery care", "Blood pressure and blood sugar checks", "Elderly care and home support", "Colostomy care", "Wound care and dressing", "Injections and nasogastric tube feeding"], "ticks")}
<div class="row"><a class="btn" href="contact.html">Book a Home Visit</a><a class="btn btn-wa" href="contact.html#whatsapp">WhatsApp Us</a></div></div>
<div>{img("hero", "A caregiver holding hands and smiling with an older woman on a sofa", "photo", lazy=False)}</div></div></section>
<div class="strip"><div class="wrap"><span>Care in your own home</span><span>Support shaped around your needs</span><span>Direct contact by WhatsApp or email</span></div></div>
''' + sec('<div class="grid">' + "".join(card_service(s) for s in SERVICES) + "</div>", "Our Services") \
    + sec(steps(), "How It Works", tint=True) \
    + sec('<div class="grid values">' + "".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t, d in [
        ("Compassion", "Kind, patient care for you and your family."), ("Respect", "Your dignity, privacy and choices come first."),
        ("Tailored support", "Care is planned around the individual."), ("Communication", "Clear updates and room for your questions.")]) + "</div>", "Why Noble") \
    + sec(testimonials(), "What Our Clients Say", tint=True) \
    + sec('<div class="grid">' + "".join(card_article(a) for a in ARTICLES[:3]) + '</div><p class="center"><a class="btn btn-line" href="insights/index.html">Explore Health Insights</a></p>', "Health Insights") \
    + sec(faq_list(FAQS[:4]) + '<p><a href="faqs.html">See all questions →</a></p>', "Common Questions", tint=True, narrow=True) + cta("{B}")
page("index.html", "Home Care Services in Nairobi", "Care at home in Nairobi: post-surgery, post-delivery, wound, elderly and colostomy care, injections and health checks.", home)

# ---------- Services ----------
page("services/index.html", "Our Services", "Browse all nine home care services from Noble Homecare Solutions.",
     head("Our Services", "Nine kinds of care at home. Each request is assessed for suitability.")
     + sec('<div class="grid">' + "".join(card_service(s, "{B}") for s in SERVICES).replace("{B}assets", "../assets") + "</div>") + cta("{B}"))

for s in SERVICES:
    slug, title, image, alt, summary, overview, who, visit, prep, urgent, faqs = s
    body = head(title, summary, '<p class="crumb"><a href="{B}services/index.html">Services</a> / ' + e(title) + "</p>") + f'''
<section><div class="wrap layout"><article>
{img(image, alt, "photo feature", lazy=False, base="../")}
<h2>Overview</h2><p>{e(overview)}</p>
<h2>Who may benefit</h2>{ul(who)}
<h2>What a visit may involve</h2><p>This is a general guide. Your visit follows your own assessment and plan.</p>{ul(visit)}
<h2>How to prepare</h2>{ul(prep)}
<div class="urgent"><h2>Safety: when to seek urgent care</h2><p>Call 999 or 112, or go to the nearest hospital. Do not wait for a home visit or message reply if you notice:</p>{ul(urgent)}</div>
<h2>Questions</h2>{faq_list(faqs)}
<p class="small">This page is general information. It does not replace assessment or advice from a qualified clinician, or hospital care.</p>
</article>
<aside><h2>Book this service</h2><a class="btn" href="../contact.html?service={quote(title)}">Book a Visit</a>
{"".join(f'<a class="btn btn-wa" href="{wa(n, "Hello Noble Homecare, I would like to ask about " + title + ".")}">WhatsApp {e(p.split()[0])}</a>' for p, _, n in CONTACTS)}
<h2>Other services</h2><ul>{"".join(f'<li><a href="{o[0]}.html">{e(o[1])}</a></li>' for o in SERVICES if o[0] != slug)}</ul></aside></div></section>''' + cta("{B}", title)
    page(f"services/{slug}.html", title, f"{summary} {NAME}, Nairobi.", body)

# ---------- About / How / Testimonials / FAQs ----------
page("about.html", "About Us", "Our mission, values and person-centred approach to care at home.",
     head("About Us", "Person-centred care that protects comfort and dignity.")
     + f'''<section><div class="wrap split"><div><h2>Our mission</h2><p>To help individuals and families receive attentive, respectful care in the place they know best: home.</p>
<h2>Our approach</h2><p>We listen first. Support is planned around the person's health needs, routines and wishes, and we say so when a clinic or hospital is the better place.</p></div>
<div>{img("hero", "A caregiver and an older woman sharing a moment at home", "photo")}<p class="small">Illustrative image.</p></div></div></section>'''
     + sec('<div class="grid values"><div><h3>Compassion</h3><p>We treat people the way we would want our own family treated.</p></div><div><h3>Dignity</h3><p>Privacy, consent and choice matter in every visit.</p></div><div><h3>Safety</h3><p>We work within professional scope and refer when needed.</p></div><div><h3>Honesty</h3><p>Clear information about what we can and cannot do.</p></div></div>', "Our values", tint=True) + cta("{B}"))

page("how-it-works.html", "How It Works", "From first enquiry to home visit and follow-up.",
     head("How It Works", "Clear steps from your first message to follow-up.") + sec(steps())
     + sec("<ol class='long'>" + "".join(f"<li><b>{a}.</b> {b}</li>" for a, b in [
         ("Enquiry", "Contact us by WhatsApp, email or the enquiry form."), ("Initial screening", "We ask a few questions to see whether home care is suitable."),
         ("Assessment", "Where appropriate, a fuller assessment of needs."), ("Care plan and quotation", "You see what is proposed and what it costs before agreeing."),
         ("Booking", "We confirm date, time and location."), ("Home visit", "Care is provided according to the plan."),
         ("Documentation", "What was done and observed is recorded."), ("Follow-up", "We review and adjust, or refer onward.")]) + "</ol>", "In detail", tint=True, narrow=True) + cta("{B}"))

page("testimonials.html", "Testimonials", "Feedback from families, published with permission.",
     head("What Our Clients Say", "We publish feedback only with permission, and respect privacy.") + sec(testimonials()) + cta("{B}"))

page("faqs.html", "Frequently Asked Questions", "Booking, areas, visits, payment, privacy and emergencies.",
     head("Frequently Asked Questions", "Answers about booking, visits, payment and privacy.") + sec(faq_list(FAQS), narrow=True) + cta("{B}"))

# ---------- Insights ----------
cats = sorted({a[2] for a in ARTICLES})
filters = '<div class="filters"><label>Search articles <input type="search" id="q"></label><label>Category <select id="cat"><option value="">All categories</option>' + "".join(f"<option>{e(c)}</option>" for c in cats) + '</select></label></div><p id="none" hidden role="status">No articles match your search.</p>'
page("insights/index.html", "Health Insights", "Practical home care guidance for patients and families.",
     head("Health Insights", "Practical guidance for patients and caregivers. General education, not individual medical advice.")
     + sec(filters + '<div class="grid">' + "".join(card_article(a, "{B}") for a in ARTICLES).replace("{B}assets", "../assets") + "</div>") + cta("{B}"))

for a in ARTICLES:
    slug, title, cat, image, summary, parts = a
    text = "".join(f"<h2>{e(h)}</h2>" + "".join(ul(x) if isinstance(x, list) else f"<p>{e(x)}</p>" for x in c) for h, c in parts)
    related = sorted((x for x in ARTICLES if x[0] != slug), key=lambda x: x[2] != cat)[:3]
    rel = "".join(f'<a class="card post" href="{x[0]}.html">{img(x[3], "", base="../")}<div><h3>{e(x[1])}</h3></div></a>' for x in related)
    body = head(title, summary, '<p class="crumb"><a href="{B}insights/index.html">Health Insights</a> / ' + e(cat) + "</p>") + sec(
        f'<p class="small">By the {NAME} editorial draft · {ARTICLE_DATE} · Clinical review: pending</p>{img(image, "", "photo feature", base="../")}{text}'
        '<p class="urgent">This article is general education and has not yet been clinically reviewed. It is not a substitute for individual clinical advice. In an emergency call 999 or 112.</p>', narrow=True) \
        + sec(f'<div class="grid">{rel}</div>', "Related articles", tint=True) + cta("{B}")
    # drafts stay out of search engines until a clinician has reviewed them
    page(f"insights/{slug}.html", title, summary, body, noindex=True)

# ---------- Contact ----------
people = "".join(f'<a class="btn btn-wa" href="{wa(n)}">WhatsApp {e(p)} · {num}</a>' for p, num, n in CONTACTS)
options = "".join(f"<option>{e(s[1])}</option>" for s in SERVICES) + "<option>Not sure yet</option>"
contact = head("Contact / Book a Visit", "Send an enquiry. A visit is confirmed only after we reply and agree it with you.") + f'''
<section><div class="wrap layout">
<form id="enquiry" novalidate data-email="{EMAIL}">
<p class="urgent">Please do not include sensitive medical details. This is not for emergencies: call 999 or 112.</p>
<p class="small">This website does not store or send your details itself. The button opens WhatsApp or your email app with your message filled in, and <b>you press send there</b>.</p>
<label>Your name *<input name="name" autocomplete="name" required maxlength="80"></label>
<label>Preferred contact method *<select name="method" required><option>WhatsApp</option><option>Phone call</option><option>Email</option></select></label>
<label>Phone number or email *<input name="contact" required maxlength="100"></label>
<label>Service of interest *<select name="service" required><option value="">Choose a service</option>{options}</select></label>
<label>General area (e.g. estate or town) *<input name="area" required maxlength="100"></label>
<div class="two"><label>Preferred date<input type="date" name="date"></label><label>Preferred time<select name="time"><option>Any time</option><option>Morning</option><option>Afternoon</option><option>Evening</option></select></label></div>
<label>Short message (optional)<textarea name="message" rows="3" maxlength="500"></textarea></label>
<label class="check"><input type="checkbox" name="consent" required> <span>I agree that {NAME} may use these details to respond to my enquiry, as described in the <a href="privacy.html">Privacy Policy</a>. *</span></label>
<p id="err" class="error" role="alert" hidden></p>
<fieldset><legend>Send through</legend>
{"".join(f'<button class="btn btn-wa" type="submit" value="{n}">WhatsApp {e(p.split()[0])}</button>' for p, _, n in CONTACTS)}
<button class="btn btn-line" type="submit" value="email">Email</button></fieldset>
<p id="status" role="status"></p>
<noscript><p>The form needs JavaScript. Please use the WhatsApp or email links on this page.</p></noscript>
</form>
<aside>{img("elderly-care", "Smiling older man at home", "photo", base="")}
<h2 id="whatsapp">Choose a WhatsApp contact</h2>{people}
<h2>Email</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>{channel("")}</aside></div></section>'''
page("contact.html", "Contact and Book a Visit", "Book a home care visit in Nairobi by WhatsApp or email.", contact)

# ---------- Legal ----------
DRAFT = '<p class="urgent">Draft: this page needs review by qualified counsel before it is relied on.</p>'
page("privacy.html", "Privacy Policy", "How Noble Homecare Solutions handles personal information.",
     head("Privacy Policy", "Last updated 26 November 2026.") + sec(DRAFT + f'''
<h2>What we collect</h2><p>When you contact us we receive what you choose to send: your name, contact details, service of interest, general area, preferred time and message. The website form does not store this; it passes it to your WhatsApp or email app for you to send.</p>
<h2>Why we use it</h2><p>To respond to your enquiry, arrange and provide care, and meet legal duties. We rely on your consent and, where care is arranged, on what is needed to provide it.</p>
<h2>Sharing</h2><p>We do not sell personal information. Messages travel through WhatsApp or your email provider under their own terms. The site is served by a hosting provider, and fonts load from Google, which may receive technical data such as your IP address.</p>
<h2>Retention</h2><p>We keep enquiry information only as long as needed for the purposes above or as the law requires.</p>
<h2>Your rights</h2><p>Under Kenya's Data Protection Act, 2019, you may ask to be informed, to access, correct or delete your data, and to object to its use. You may complain to the Office of the Data Protection Commissioner.</p>
<h2>Contact</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>''', narrow=True))
page("terms.html", "Terms and Service Disclaimer", "Service limits, emergencies, cancellations and website terms.",
     head("Terms and Service Disclaimer", "Last updated 26 November 2026.") + sec(DRAFT + '''
<h2>Not an emergency service</h2><p>In an emergency call 999 or 112, or go to the nearest hospital. Do not rely on the website, WhatsApp or email.</p>
<h2>Health information</h2><p>Website content is general education. It does not diagnose, prescribe or replace individual clinical advice.</p>
<h2>Service limits</h2><p>Services are subject to assessment, professional scope, prescriptions where required, availability and location. An enquiry is not a confirmed booking. We may decline or refer a request. No outcome is guaranteed.</p>
<h2>Fees and cancellations</h2><p>Fees, payment and cancellation terms are agreed with you in the quotation before a visit.</p>
<h2>Your responsibilities</h2><p>Give accurate information, share relevant changes, and provide a safe environment for caregivers.</p>''', narrow=True))

page("404.html", "Page not found", "The page could not be found.",
     head("Page not found", "The page may have moved.") + sec('<p class="center"><a class="btn" href="{B}index.html">Go to the home page</a></p>'), noindex=True, root_relative=True)

(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in pages) + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
(ROOT / ".nojekyll").write_text("")
print("built", len(list(ROOT.rglob("*.html"))), "pages")
