"""Generates the static site into the repository root. Usage: python3 tools/build.py"""
from hashlib import md5
from html import escape as e
import json
from pathlib import Path
from urllib.parse import quote
from PIL import Image
from content import *
from articles import load

ROOT = Path(__file__).resolve().parent.parent
VERSION = md5((ROOT / "assets/style.css").read_bytes() + (ROOT / "assets/site.js").read_bytes()).hexdigest()[:8]
pages = []


# The "Ask us" helper: site facts plus tools/chat.js, written to assets/chat.js
CHAT_WORDS = {"post-delivery-care": r"deliver|birth|postpartum|newborn|baby|new (mother|mum|mom)|matern|breastfe|c-?section",
              "post-surgery-care": r"surg|operation|discharg", "wound-care-and-dressing": r"wound|dressing|ulcer|bed ?sore",
              "blood-pressure-checks": r"pressure|hypertens|\bbp\b", "elderly-care-and-home-support": r"elder|\bold(er)?\b|\baged\b|senior|parent|grand",
              "colostomy-care": r"colostom|stoma", "injection-administration": r"inject|\biv\b|drip|jab",
              "blood-sugar-checks": r"sugar|glucose|diabet", "nasogastric-tube-feeding": r"nasogastric|\bng\b|tube|feeding"}
chat_data = {"email": EMAIL, "faqs": FAQS,
             "contacts": [{"name": p, "phone": n, "intl": i} for p, n, i in CONTACTS],
             "services": [{"name": s[1], "summary": s[4], "url": f"services/{s[0]}.html", "match": CHAT_WORDS[s[0]]} for s in SERVICES]}
chat_js = f"const DATA = {json.dumps(chat_data, ensure_ascii=False)};\n" + (ROOT / "tools/chat.js").read_text(encoding="utf-8")
(ROOT / "assets/chat.js").write_text(chat_js, encoding="utf-8")
CHAT_VERSION = md5(chat_js.encode()).hexdigest()[:8]


def wa(number, msg="Hello Noble Homecare, I would like to ask about your services."):
    return f"https://wa.me/{number}?text={quote(msg)}"


def img(name, alt, cls="", lazy=True, base=""):
    w, h = Image.open(ROOT / "assets/img" / f"{name}.webp").size
    extra = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    stamp = md5((ROOT / "assets/img" / f"{name}.webp").read_bytes()).hexdigest()[:8]
    return f'<img src="{base}assets/img/{name}.webp?v={stamp}" alt="{e(alt)}" width="{w}" height="{h}" class="{cls}"{extra}>'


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
    return f'<a class="card post" data-cat="{e(a["category"])}" href="{base}insights/{a["slug"]}.html">{img(a["image"], "", base=base)}<div><span class="tag">{e(a["category"])}</span><h3>{e(a["title"])}</h3><p>{e(a["summary"])}</p><span class="more">Read article →</span></div></a>'


def stars(n):
    return f'<p class="stars" role="img" aria-label="Rated {n} out of 5">{"★" * n}{"☆" * (5 - n)}</p>'


def review(t, cls=""):
    initials = "".join(w[0] for w in t["name"].split())
    return f'<figure class="{cls}">{stars(t["stars"])}<blockquote>“{e(t["text"])}”</blockquote><figcaption><span aria-hidden="true">{e(initials)}</span>{e(t["name"])}</figcaption></figure>'


def testimonials():
    if TESTIMONIALS:
        return '<div class="grid">' + "".join(review(t, "quote") for t in TESTIMONIALS) + "</div>"
    msg = "Hello Noble Homecare, I would like to share feedback about my care."
    return f'<div class="note center"><p>Client feedback will appear here once it has been approved for publication.</p><p>Have we cared for you or your family? <a href="{wa(CONTACTS[0][2], msg)}">Share your experience</a>.</p></div>'


NAV = [("index.html", "Home"), ("services/index.html", "Services"), ("about.html", "About"), ("how-it-works.html", "How It Works"),
       ("insights/index.html", "Health Insights"), ("testimonials.html", "Testimonials"), ("faqs.html", "FAQs"), ("contact.html", "Contact")]


ICONS = {
    "home": '<path d="M3 11 12 4l9 7v9H5v-9M10 20v-6h4v6"/>',
    "services": '<path d="M12 20s-8-4.6-8-10.5A4.5 4.5 0 0 1 12 7a4.5 4.5 0 0 1 8 2.5C20 15.400 12 20 12 20Z"/><path d="M12 9.500v5M9.500 12h5"/>',
    "steps": '<path d="M4 19h5v-5h5V9h6V4"/><circle cx="5" cy="9" r="2"/>',
    "about": '<circle cx="9" cy="8" r="3.500"/><path d="M3 20c0-4 3-6 6-6s6 2 6 6M16 5a3 3 0 0 1 0 6M18 14.500c2 .8 3 2.700 3 5.500"/>',
    "insights": '<path d="M12 6c-2-1.500-5-2-9-1v14c4-1 7-.5 9 1 2-1.500 5-2 9-1V5c-4-1-7-.5-9 1Zm0 0v14"/>',
    "quote": '<path d="M4 5h16v11H11l-5 4v-4H4Z"/><path d="m12 7.500 1 2 2.200.3-1.600 1.500.4 2.200-2-1.100-2 1.100.4-2.200-1.600-1.500 2.200-.3Z"/>',
    "faq": '<circle cx="12" cy="12" r="9"/><path d="M9.500 9.500a2.500 2.500 0 1 1 3.500 2.300c-.7.3-1 .9-1 1.700M12 17h.01"/>',
    "book": '<rect x="4" y="5" width="16" height="16" rx="2"/><path d="M8 3v4M16 3v4M4 10h16M9 15l2 2 4-4"/>',
    "chat": '<path d="M12 3a9 9 0 0 0-7.800 13.500L3 21l4.700-1.200A9 9 0 1 0 12 3Z"/><path d="M9 9c0 3 3 6 6 6l1-1.500-2-1-1 1c-1-.4-2-1.500-2.500-2.500l1-1-1-2Z"/>',
    "channel": '<path d="M4 10v4h3l9 5V5l-9 5ZM19 9.500a3.500 3.500 0 0 1 0 5M7 14l1 6h3"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
}


def icon(name):
    return f'<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


NAV_ICONS = ["home", "services", "about", "steps", "insights", "quote", "faq", "book"]


def business_data(path, url):
    """Schema.org details for search engines. Only facts shown on the site: no address, hours, prices or ratings."""
    ident = SITE_URL + "#business"
    area = {"@type": "City", "name": "Nairobi", "containedInPlace": {"@type": "Country", "name": "Kenya"}}
    business = {"@type": "LocalBusiness", "@id": ident, "name": NAME, "url": SITE_URL, "slogan": TAGLINE,
                "description": "Home care services in Nairobi, Kenya.", "email": EMAIL,
                "telephone": ["+" + n for _, _, n in CONTACTS], "areaServed": area,
                "logo": SITE_URL + "assets/img/icon-512.png", "image": SITE_URL + "assets/img/hero.webp",
                "contactPoint": [{"@type": "ContactPoint", "contactType": "customer service", "name": p,
                                  "telephone": "+" + n} for p, _, n in CONTACTS]}
    service = lambda s: {"@type": "Service", "name": s[1], "description": s[4], "url": f"{SITE_URL}services/{s[0]}.html"}
    if path in ("index.html", "contact.html", "about.html", "services/index.html"):
        business["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": "Home care services",
                                       "itemListElement": [{"@type": "Offer", "itemOffered": service(s)} for s in SERVICES]}
        data = business
    else:
        match = [s for s in SERVICES if path == f"services/{s[0]}.html"]
        if not match:
            return ""
        data = {**service(match[0]), "areaServed": area,
                "provider": {"@type": "LocalBusiness", "@id": ident, "name": NAME, "url": SITE_URL,
                             "telephone": "+" + CONTACTS[0][2], "image": business["image"], "areaServed": area}}
    text = json.dumps({"@context": "https://schema.org", **data}, ensure_ascii=False).replace("<", "\\u003c")
    return f'<script type="application/ld+json">{text}</script>'


def page(path, title, desc, body, noindex=False, root_relative=False):
    is_home = path == "index.html"
    depth = path.count("/")
    base = "/" + SITE_URL.split("/", 3)[3] if root_relative else "../" * depth
    section = path.split("/")[0] + "/index.html" if depth else path
    current = lambda h: " aria-current=page" if h == section else ""
    nav = "".join(f'<li><a href="{base}{h}"{current(h)}>{icon(i)}<span>{t}</span></a></li>' for (h, t), i in zip(NAV, NAV_ICONS))
    tabbar = "".join(f'<a href="{base}{h}"{current(h)}>{icon(i)}<span>{t}</span></a>' for h, t, i in [
        ("index.html", "Home", "home"), ("services/index.html", "Services", "services"), ("contact.html", "Book", "book"), ("insights/index.html", "Insights", "insights")])
    top = " | ".join(f'<a href="{wa(n)}">{num} – {e(p)}</a>' for p, num, n in CONTACTS)
    url = SITE_URL + ("" if path == "index.html" else path.removesuffix("index.html"))
    brand = f'<a class="brand" href="{base}index.html"><img src="{base}assets/img/logo.svg" alt="" width="64" height="52"><span><b>Noble</b><b>Homecare Solutions</b><i>{TAGLINE}</i></span></a>'
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    channel_link = f' · <a href="{e(WHATSAPP_CHANNEL_URL)}">WhatsApp Channel</a>' if WHATSAPP_CHANNEL_URL else ""
    legal = f'<a href="{base}privacy.html">Privacy</a> · <a href="{base}terms.html">Terms</a>{channel_link}'
    emergency = 'Emergency? Call <a href="tel:999">999</a> or <a href="tel:112">112</a>'
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)} | {NAME}</title>
<meta name="description" content="{e(desc)}">{robots}
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)} | {NAME}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE_URL}assets/img/hero.webp">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:url" content="{url}">
{business_data(path, url)}
<meta name="theme-color" content="#0B2A4A">
<link rel="manifest" href="{base}manifest.webmanifest">
<link rel="icon" href="{base}assets/img/icon-192.png">
<link rel="apple-touch-icon" href="{base}assets/img/icon-192.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{base}assets/style.css?v={VERSION}">
</head>
<body class="{"is-home" if is_home else "inner"}">
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><a href="mailto:{EMAIL}">{EMAIL}</a><span>WhatsApp: {top}</span></div></div>
<header><div class="wrap">{brand}
<button class="menu" aria-expanded="false" aria-controls="nav">{icon("menu")}<span>Menu</span></button>
<nav id="nav" aria-label="Main"><ul>{nav}</ul><p class="navnote">{legal}<br>{emergency}</p></nav></div></header>
<main id="main">
{body.replace("{B}", base)}
</main>
<footer><div class="wrap"><span>© 2026 {NAME}</span><span>{legal}</span><span>Not an emergency service. {emergency}</span></div></footer>
<div class="tabbar">{tabbar}<button class="menu" aria-expanded="false" aria-controls="nav">{icon("menu")}<span>Menu</span></button></div>
<script src="{base}assets/site.js?v={VERSION}" defer></script>
<script src="{base}assets/chat.js?v={CHAT_VERSION}" defer></script>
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


def pager(panels, nxt=None, narrow=False):
    """Click-through panels. nxt = (href, label) of the following page. Without JavaScript all panels show."""
    body = "".join(f'<div class="panel" data-title="{e(t)}"><h2>{e(t)}</h2>{h}</div>' for t, h in panels)
    link = f' data-next="{nxt[0]}" data-next-label="{e(nxt[1])}"' if nxt else ""
    return f'<section class="screen"><div class="wrap{" narrow" if narrow else ""} pager"{link}>{body}</div></section>'


def side(image, alt, content, base=""):
    return f'<div class="duo"><div>{content}</div>{img(image, alt, "photo", base=base)}</div>'


# ---------- Home: one screen, big buttons ----------
tiles = [("services/index.html", "Our Services", "services"), ("how-it-works.html", "How It Works", "steps"), ("about.html", "About Us", "about"),
         ("insights/index.html", "Health Insights", "insights"), ("testimonials.html", "Testimonials", "quote"), ("faqs.html", "FAQs", "faq"),
         ("contact.html", "Book a Visit", "book"), ("contact.html#whatsapp", "WhatsApp Us", "chat")]
if WHATSAPP_CHANNEL_URL:
    tiles.append((WHATSAPP_CHANNEL_URL, "Our Channel", "channel"))
menu_tiles = "".join(f'<a class="tile t{n}" href="{e(h)}">{icon(i)}<span>{t}</span></a>' for n, (h, t, i) in enumerate(tiles))
quotes = "".join(review(t) for t in TESTIMONIALS)
reviews = f'''<section class="reviews wrap" aria-labelledby="rv-title"><div class="rv-head"><h2 id="rv-title">What Our Clients Say</h2><p>Compassion, professionalism and care that makes a difference.</p></div>
<button type="button" class="rv" data-step="-1" aria-label="Previous review">‹</button>
<div class="rv-list" aria-live="polite">{quotes}</div><button type="button" class="rv" data-step="1" aria-label="Next review">›</button></section>''' if TESTIMONIALS else ""
home = f'''<div class="home"><section class="hero">{img("hero", "A caregiver holding hands and smiling with an older woman on a sofa", "hero-img", lazy=False)}
<div class="wrap"><div class="hero-text"><h1>Professional Homecare in <em>Nairobi, Kenya</em></h1><p class="slogan">{TAGLINE}</p><p class="lead">Compassionate, attentive care, right at your home.</p>
<div class="row"><a class="btn btn-hot" href="services/index.html">Explore Our Services →</a><a class="btn btn-light" href="contact.html">Book a Home Visit</a></div>
<button class="install" type="button" hidden>⬇ Install the app</button></div></div></section>
{reviews}<nav class="tiles wrap" aria-label="Quick menu"><h2>Where would you like to go?</h2>{menu_tiles}</nav></div>'''
page("index.html", "Home Care Services in Nairobi", "Care at home in Nairobi: post-surgery, post-delivery, wound, elderly and colostomy care, injections and health checks.", home)

# ---------- Services ----------
grid = "".join(f'<a class="stile" href="{s[0]}.html">{img(s[2], s[3], base="../", lazy=False)}<span>{e(s[1])}</span></a>' for s in SERVICES)
page("services/index.html", "Our Services", "Browse all nine home care services from Noble Homecare Solutions.",
     head("Our Services", "Tap a service to open it.")
     + f'<section class="screen"><div class="wrap"><div class="sgrid">{grid}</div><p class="after"><a class="btn" href="../about.html">Next page: About Us →</a></p></div></section>')

for n, s in enumerate(SERVICES):
    slug, title, image, alt, summary, overview, who, visit, prep, urgent, faqs = s
    book = f'<p class="row"><a class="btn" href="../contact.html?service={quote(title)}">Book this service</a>' + "".join(
        f'<a class="btn btn-wa" href="{wa(num, "Hello Noble Homecare, I would like to ask about " + title + ".")}">WhatsApp {e(p.split()[0])}</a>' for p, _, num in CONTACTS) + "</p>"
    nxt = (f"{SERVICES[n + 1][0]}.html", SERVICES[n + 1][1]) if n + 1 < len(SERVICES) else ("../about.html", "About Us")
    panel = lambda text: side(image, alt, text + book, base="../")
    body = head(title, summary, '<p class="crumb"><a href="{B}services/index.html">← All services</a></p>') + pager([
        ("Overview", panel(f"<p>{e(overview)}</p>")),
        ("Who may benefit", panel(ul(who))),
        ("The visit", panel("<p>A general guide. Your visit follows your own assessment and plan.</p>" + ul(visit))),
        ("How to prepare", panel(ul(prep))),
        ("Safety", f'<div class="urgent"><p>Call 999 or 112, or go to the nearest hospital. Do not wait for a home visit or message reply if you notice:</p>{ul(urgent)}</div>'),
        ("Questions", panel(faq_list(faqs) + '<p class="small">General information only. It does not replace assessment or advice from a qualified clinician, or hospital care.</p>')),
    ], nxt)
    page(f"services/{slug}.html", title, f"{summary} {NAME}, Nairobi.", body)

# ---------- About / How / Testimonials / FAQs ----------
def boxes(items):
    return '<div class="grid values">' + "".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t, d in items) + "</div>"


page("about.html", "About Us", "Our mission, values and person-centred approach to care at home.",
     head("About Us", "Person-centred care that protects comfort and dignity.") + pager([
         ("Our mission", side("hero", "A caregiver and an older woman sharing a moment at home", "<p class='lead'>To help individuals and families receive attentive, respectful care in the place they know best: home.</p><p class='small'>Illustrative image.</p>")),
         ("Our approach", side("art-elderly", "", "<p>We listen first. Support is planned around the person's health needs, routines and wishes, and we say so when a clinic or hospital is the better place.</p>")),
         ("Our values", boxes([("Compassion", "We treat people the way we would want our own family treated."), ("Dignity", "Privacy, consent and choice matter in every visit."),
                               ("Safety", "We work within professional scope and refer when needed."), ("Honesty", "Clear information about what we can and cannot do.")])),
     ], ("how-it-works.html", "How It Works")))

page("how-it-works.html", "How It Works", "From first enquiry to home visit and follow-up.",
     head("How It Works", "Click through each stage, from your first message to follow-up.") + pager([
         (title, side(pic, "", f"<p class='step-no'>Step {n} of 5</p><p class='lead'>{text}</p>"))
         for n, ((title, text), pic) in enumerate(zip([
             ("Enquiry", "Contact us by WhatsApp, email or the enquiry form."),
             ("Screening and assessment", "We ask a few questions to see whether home care is suitable, and assess your needs where appropriate."),
             ("Care plan and quotation", "You see what is proposed and what it costs before agreeing. Then we confirm date, time and location."),
             ("Home visit", "Care is provided according to the plan, and what was done and observed is recorded."),
             ("Follow-up", "We review progress and adjust the plan, or refer you onward.")],
             ["hero", "blood-pressure", "art-bp", "wound-care", "art-elderly"]), 1)
     ], ("insights/index.html", "Health Insights")))

page("testimonials.html", "Testimonials", "Feedback from families, published with permission.",
     head("What Our Clients Say", "We publish feedback only with permission, and respect privacy.")
     + pager([("Client feedback", testimonials())], ("faqs.html", "FAQs"), narrow=True))

page("faqs.html", "Frequently Asked Questions", "Booking, areas, visits, payment, privacy and emergencies.",
     head("Frequently Asked Questions", "Choose a topic.") + pager([
         ("Booking and areas", faq_list(FAQS[0:2] + FAQS[4:5])), ("Your visit", faq_list(FAQS[2:4] + FAQS[5:7])),
         ("Privacy and emergencies", faq_list(FAQS[7:9]))], ("contact.html", "Contact"), narrow=True))

# ---------- Insights ----------
ARTICLES = load()
for old in (ROOT / "insights").glob("*.html"):   # unpublished or deleted articles disappear
    old.unlink()
cats = sorted({a["category"] for a in ARTICLES})
filters = '<div class="filters"><label>Search articles <input type="search" id="q"></label><label>Category <select id="cat"><option value="">All categories</option>' + "".join(f"<option>{e(c)}</option>" for c in cats) + '</select></label></div><p id="none" hidden role="status">No articles match your search.</p>'
page("insights/index.html", "Health Insights", "Practical home care guidance for patients and families.",
     head("Health Insights", "Practical guidance for patients and caregivers. General education, not individual medical advice.")
     + sec(filters + '<div class="grid three paged">' + "".join(card_article(a, "{B}") for a in ARTICLES).replace("{B}assets", "../assets") + '</div><div class="pages" hidden></div><p class="center"><a href="../testimonials.html">Next page: Testimonials →</a></p>'))

for n, a in enumerate(ARTICLES):
    nxt = (f"{ARTICLES[n + 1]['slug']}.html", ARTICLES[n + 1]["title"]) if n + 1 < len(ARTICLES) else ("../testimonials.html", "Testimonials")
    panels = [(h, side(a["image"], "", html, base="../")) for h, html in a["parts"]]
    review = f"Clinically reviewed by {a['reviewed_by']}" if a["reviewed_by"] else "Clinical review: pending"
    body = head(a["title"], a["summary"], '<p class="crumb"><a href="{B}insights/index.html">← Health Insights</a> / ' + e(a["category"]) + "</p>") + pager(panels, nxt) + sec(
        f'<p class="small">{NAME} · {a["date"].day} {a["date"]:%B %Y} · {e(review)}. General education, not a substitute for individual clinical advice. In an emergency call 999 or 112.</p>')
    # articles stay out of search engines until a clinical reviewer is named
    page(f"insights/{a['slug']}.html", a["title"], a["summary"], body, noindex=not a["reviewed_by"])

# ---------- Contact ----------
people = "".join(f'<a class="btn btn-wa" href="{wa(n)}">WhatsApp {e(p)} · {num}</a>' for p, num, n in CONTACTS)
options = "".join(f"<option>{e(s[1])}</option>" for s in SERVICES) + "<option>Not sure yet</option>"
contact = head("Contact / Book a Visit", "Send an enquiry. A visit is confirmed only after we reply and agree it with you.") + f'''
<section class="screen"><div class="wrap switch tabs"><button type="button" class="tab" data-view="form">Send an enquiry</button><button type="button" class="tab" data-view="wa">WhatsApp &amp; email</button></div><div class="wrap layout">
<form id="enquiry" novalidate data-email="{EMAIL}">
<p class="urgent">No sensitive medical details, please. Emergencies: call 999 or 112. Nothing is sent until <b>you press send</b> in WhatsApp or email.</p>
<div class="pager inform"><div class="panel" data-title="1. Your details"><div class="two"><label>Your name *<input name="name" autocomplete="name" required maxlength="80"></label>
<label>Preferred contact method *<select name="method" required><option>WhatsApp</option><option>Phone call</option><option>Email</option></select></label>
<label>Phone number or email *<input name="contact" required maxlength="100"></label>
<label>Service of interest *<select name="service" required><option value="">Choose a service</option>{options}</select></label>
<label>General area (e.g. estate or town) *<input name="area" required maxlength="100"></label></div></div>
<div class="panel" data-title="2. Visit and send">
<div class="two"><label>Preferred date<input type="date" name="date"></label><label>Preferred time<select name="time"><option>Any time</option><option>Morning</option><option>Afternoon</option><option>Evening</option></select></label></div>
<label>Short message (optional)<textarea name="message" rows="3" maxlength="500"></textarea></label>
<label class="check"><input type="checkbox" name="consent" required> <span>I agree that {NAME} may use these details to respond to my enquiry, as described in the <a href="privacy.html">Privacy Policy</a>. *</span></label>
<fieldset><legend>Send through</legend>
{"".join(f'<button class="btn btn-wa" type="submit" value="{n}">WhatsApp {e(p.split()[0])}</button>' for p, _, n in CONTACTS)}
<button class="btn btn-line" type="submit" value="email">Email</button></fieldset></div></div>
<p id="err" class="error" role="alert" hidden></p>
<p id="status" role="status"></p>
<noscript><p>The form needs JavaScript. Please use the WhatsApp or email links on this page.</p></noscript>
</form>
<aside id="whatsapp"><h2>Choose a WhatsApp contact</h2>{people}
<h2>Email</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>{channel("")}</aside></div></section>'''
page("contact.html", "Contact and Book a Visit", "Book a home care visit in Nairobi by WhatsApp or email.", contact)

# ---------- Legal ----------
DRAFT = '<p class="urgent">Draft: this page needs review by qualified counsel before it is relied on.</p>'
page("privacy.html", "Privacy Policy", "How Noble Homecare Solutions handles personal information.",
     head("Privacy Policy", "Last updated 26 November 2026.") + pager([
         ('What we collect', DRAFT + f'''<p>When you contact us we receive what you choose to send: your name, contact details, service of interest, general area, preferred time and message. The website form does not store this; it passes it to your WhatsApp or email app for you to send.</p>'''),
         ('Why we use it', DRAFT + f'''<p>To respond to your enquiry, arrange and provide care, and meet legal duties. We rely on your consent and, where care is arranged, on what is needed to provide it.</p>'''),
         ('Sharing', DRAFT + f'''<p>We do not sell personal information. Messages travel through WhatsApp or your email provider under their own terms. The site is served by a hosting provider, and fonts load from Google, which may receive technical data such as your IP address.</p>'''),
         ('Retention', DRAFT + f'''<p>We keep enquiry information only as long as needed for the purposes above or as the law requires.</p>'''),
         ('Your rights', DRAFT + f'''<p>Under Kenya's Data Protection Act, 2019, you may ask to be informed, to access, correct or delete your data, and to object to its use. You may complain to the Office of the Data Protection Commissioner.</p>'''),
         ('Contact', DRAFT + f'''<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>''')], narrow=True))
page("terms.html", "Terms and Service Disclaimer", "Service limits, emergencies, cancellations and website terms.",
     head("Terms and Service Disclaimer", "Last updated 26 November 2026.") + pager([
         ('Not an emergency service', DRAFT + '''<p>In an emergency call 999 or 112, or go to the nearest hospital. Do not rely on the website, WhatsApp or email.</p>'''),
         ('Health information', DRAFT + '''<p>Website content is general education. It does not diagnose, prescribe or replace individual clinical advice.</p>'''),
         ('Service limits', DRAFT + '''<p>Services are subject to assessment, professional scope, prescriptions where required, availability and location. An enquiry is not a confirmed booking. We may decline or refer a request. No outcome is guaranteed.</p>'''),
         ('Fees and cancellations', DRAFT + '''<p>Fees, payment and cancellation terms are agreed with you in the quotation before a visit.</p>'''),
         ('Your responsibilities', DRAFT + '''<p>Give accurate information, share relevant changes, and provide a safe environment for caregivers.</p>''')], narrow=True))

page("404.html", "Page not found", "The page could not be found.",
     head("Page not found", "The page may have moved.") + sec('<p class="center"><a class="btn" href="{B}index.html">Go to the home page</a></p>'), noindex=True, root_relative=True)

(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in pages) + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
(ROOT / ".nojekyll").write_text("")
print("built", len(list(ROOT.rglob("*.html"))), "pages")
