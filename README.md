# Noble Homecare Solutions website

Static multi-page website. No server or database.

## Publish with GitHub Pages
Settings → Pages → Source: **Deploy from a branch** → `main`, folder `/ (root)` → Save.
Address: https://tor-webb.github.io/noble-home/

## Use it as a phone app
Open the live site on a phone. Android (Chrome): tap **Install the app** or the menu's *Add to Home screen*.
iPhone (Safari): Share → *Add to Home Screen*. This is a web app, not a Play Store or App Store app.

## Articles
Admins publish from Pages CMS; see [ADMIN.md](ADMIN.md). A GitHub Action rebuilds the site.

## Photos
See [PHOTOS.md](PHOTOS.md) for replacing images with full-size ones.

## Edit content
1. Edit `tools/content.py` (contacts, services, articles, FAQs, testimonials, WhatsApp Channel link).
2. Run `pip install -r tools/requirements.txt` once, then `python3 tools/build.py`.
3. Commit and push.

The `.html` files are generated, so edit the source, not the pages.

Preview locally: `python3 -m http.server`, then open http://localhost:8000.

## "Ask us" helper
Automatic answers built from `tools/content.py` by keyword matching in `tools/chat.js`. It is not generative AI, runs in
the visitor's browser and stores nothing. Edit the FAQs or services and rebuild to change its answers.

## Enquiry form
The form opens WhatsApp or the visitor's email app with the details filled in; the visitor presses send.
Nothing is stored. A backend (Phase 2) would be needed for direct submission, with spam protection and secure storage.

## Launch checklist
- [ ] Confirm logo, service area (site says Nairobi), operating hours and pricing approach
- [ ] Clinical lead reviews all nine service pages, safety advice, FAQs and articles
- [ ] After review, name the reviewer in each article's **Clinically reviewed by** field
- [x] Four client reviews published (owner confirmed approval). Keep a written record of each permission, especially
      where a review mentions a relative's health
- [ ] Legal review of Privacy Policy and Terms, then remove the draft notices
- [ ] Check licensing, professional practice and data-protection registration requirements
- [ ] Replace images with original photos if available (same file names). See PHOTOS.md; confirm usage rights
      for supplied photos, and do not present anyone shown as real staff or clients
- [ ] Confirm the WhatsApp Channel name (given as "Elite Homecare Nairobi") and add any social links
- [ ] Update `SITE_URL` if using a custom domain
- [ ] Test every link and the form on a real phone

## Later phases
Admin dashboard (bookings, content, approved testimonials) with authentication, roles, audit logs and backups.
No clinical records should be kept in this public site or repository.
