# DAS Website – Project Handoff for Claude Code

New website for **DAS – Deutsche Antriebs- und Steuerungstechnik GmbH** (Nottuln, Germany), a maker of drives and control units for industrial doors. It replaces the WordPress site at https://das-automation.com.

- **Owner:** Oliver Degen (managing director). Talks to Claude in German and English; **website content is German first, English second.**
- **Repo:** https://github.com/OliverDegen/das-website (private), branch `main`.
- **Local path:** `C:\Users\Oliver Degen\Projekte\Webseiten\Testseite`.
- **Status:** **Live on https://das-automation.com since 06.12.2026**, served as a WordPress theme (`das-website`) that answers every public URL with the static pages. German at `/<slug>/`, English at `/en/<slug>/`; the old Elementor URLs redirect (301). Switching the theme back to Hello Elementor restores the old site. The theme is built from this repo with `python tools/build_theme.py` (Python 3; raise `VER` in the script first), which writes `build/das-website-theme.zip`. Upload that zip in wp-admin (Design > Themes > upload, replace the active theme). A push to GitHub alone does not change the live site.

## Tech stack

Plain static HTML + one CSS file + one small JS file. No build step, framework, package manager or server.

- Open any `.html` file directly in a browser (`file://` works). All paths are relative.
- `style.css`: the only stylesheet, shared by all pages.
- `site.js`: only toggles the nav's `scrolled` state and closes the language menu on outside click / Escape. The site works fully without it. The scroll effects of design v2 were removed on purpose.
- Font: system font stack (`"Segoe UI", system-ui, -apple-system, Roboto, Arial`). Montserrat was tried and reverted at the owner's request; don't reintroduce web fonts without asking.
- **No external requests:** no cookies, no analytics, no Google Fonts. Google Maps (contact page) loads only after a click. The privacy policy states all of this, so **if you add any third-party resource, update `datenschutz.html` and `en/privacy.html` too.**

## Pages (30): German in the root, English in `en/`

| German (root) | English (`en/`) | Content |
|---|---|---|
| `index.html` | `index.html` | Home: hero slider, key figures, 4 product lines, range, "why DAS", service block, CTA |
| `produkte.html` | `products.html` | Overview: door types, 4 lines, comparison table |
| `premium-line.html` | `premium-line.html` | Product line with model table and item numbers |
| `professional-line.html` | `professional-line.html` | " |
| `economy-line.html` | `economy-line.html` | " |
| `inverter-line.html` | `inverter-line.html` | " |
| `steuerungen.html` | `control-units.html` | DAS Basic / DAS Advanced control units |
| `kabel-zubehoer.html` | `cables-accessories.html` | Cables, accessories, spare parts (tables) |
| `garagentorantriebe.html` | `garage-door-operators.html` | Aurum garage door operators |
| `service.html` | `service.html` | Service offering |
| `ueber-uns.html` | `about.html` | About us |
| `kontakt.html` | `contact.html` | Contact cards, mailto form, click-to-load map |
| `agb.html` | `terms.html` | Terms & conditions (EN is a convenience translation) |
| `impressum.html` | `legal-notice.html` | Legal notice (§ 5 DDG) |
| `datenschutz.html` | `privacy.html` | Privacy policy |

## Page anatomy and conventions (important)

There are **no templates or includes.** Every page contains its full header, nav and footer, so **changes to the nav or footer must be applied to all 30 files** (a scripted find/replace is fine; check the count afterwards).

Each page has:

1. **`<head>`:** `<title>`, `<meta name="description">`, `hreflang` alternate links (de/en pair), `style.css` (`../style.css` in `en/`).
2. **`<header>`:** logo (`.logo-mark` with `logo-text.png` and the separately rotating `logo-gear.png`), nav `<ul id="menu">` (Home, Produkte, Service, Über uns, Kontakt button), language menu, mobile menu button. Directly after `<body>` sits the loading screen `<div id="loader">` with its inline script (shown only on the first page of a visit).
   - Mark the current page with `aria-current="page"` on its nav link.
   - Language switch: `<details class="lang">` with inline SVG flags and a `.lang-menu` holding two links. **It must link to the counterpart page**, not the home page.
3. **`<main id="inhalt">`:**
   - Starts with `.hero` (home) or `.page-head` (subpages).
   - Both contain `<div class="slides">` with 4 empty `<span>`s: a CSS-only image slider using `img/slide-1..4.jpg`.
   - Then `<section>`s, usually ending with a contact box `<section id="kontakt">` containing `.cta`.
4. **`<footer>`:** USP row, 4 columns, and a `.legal-bar` with Impressum / Datenschutz / AGB links.
5. **Before `</body>`:** a year script and `<script src="site.js" defer>` (`../site.js` in `en/`).

**Adding a page:** copy the most similar existing page (DE and EN), replace `<main>`, title, description, `hreflang` and lang-switch links, then add it to the nav or footer on all pages if needed.

**Reusable CSS components** (all in `style.css`):
- Layout: `.wrap`, `section.tight`, `.alt` (grey dotted background), `.section-head` with `.kicker`, `.split` / `.split.reverse`.
- Content blocks: `.lines` + `.card` (product cards), `.range` (image tiles), `.checks`, `.facts`, `.badges`, `.variants`, `.table-wrap` + `table`, `.service-grid`, `.stats`/`.stat`, `.values`, `.flow` (numbered steps), `.glance`, `.sec` + `.toc` (legal pages), `.cta` + `.contact-list`.
- `.todo`: a yellow placeholder marker. **Search for `class="todo"` before going live.**

**Design tokens** (top of `style.css`, overridden in "DESIGN 2.0"):
- Purple `#6a1b9a`, dark purple `#4a126d`, accent `#a855e8`, gradient `var(--grad)`.
- Ink `#150f1e`, soft purple `#f3ecf8`.
- Black-red-gold line at the top of the page (from the logo).

**Owner's design wishes (keep):**
- Floating glass nav.
- Flat **3D buttons** (3 px bottom edge), including the nav items.
- Service block in the **button purple** with white 3D cards.
- Light footer with the **normal logo** (not inverted) and the logo-gear watermark.

### Design 2.1 to 2.6 (December 2026)

A rework appended as blocks "DESIGN 2.1" to "DESIGN 2.6" at the end of `style.css`: section kickers, emoji and decorative arrows removed, em-dashes removed from the copy, a cleaner floating nav (white, rounded, 64 px), a flag language menu, reworked phone layout (up to 760 px), lighter picture overlay, loading screen. Icons are inline SVG line icons, not emoji. Keep it that way.

### Known tech debt in `style.css`

The file was built up in layers. Base styles come first, then "DESIGN 2.0" (from about line 556), then several later override blocks: the service block was restyled 4× and the buttons 3×. **The last rule wins.** A cleanup that merges the overrides into single rules would make maintenance easier. Do it only together with before/after screenshots, so the look doesn't change.

## Assets (`img/`)

- `logo.png` (transparent, 615×200, from `Documents\DAS\DAS Logo  Final vertikal.jpg`) and `logo-zahnrad.png` (gear only, for watermarks).
- `slide-1..4.jpg` and `service-fahrzeug.jpg`: AI-generated pictures (ChatGPT, December 2026) in the brand purple; they replaced the pictures of the old site.
- `logo-text.png` / `logo-gear.png`: the logo split into lettering and gear, so the gear can spin (loading screen, hover on the nav logo).
- `line-*.jpg`, `premium-*.jpg`, `*-entriegler.jpg`: product-line photos, some cropped out of the data sheets.
- **Unused** (can be deleted): `lager.jpg`, `hero-verladetore.jpg`, `aurum-antrieb.jpg`.
- **Original sources on the owner's PC:**
  - `C:\Users\Oliver Degen\Pictures`: product photos; data-sheet images `SD *.jpg`, `Promo *.jpg`; `Accessories & Spare Parts.jpg`.
  - `C:\Users\Oliver Degen\Documents\DAS`: logo exports. That folder also holds **private documents; open only the logo files.**
  - Ignore the `Silvelox` / `Poulyen` folders and the Nice/Tornado images in Pictures (other brands).
- **Never publish prices.** The data sheets contain list and net prices; the site only says "Preise auf Anfrage".

## Company data (from the old site's Impressum)

DAS – Deutsche Antriebs und Steuerungstechnik GmbH, Otto-Hahn-Str. 3, 48301 Nottuln.
- Amtsgericht Coesfeld HRB 19129, USt-ID DE335521607, represented by Oliver Degen.
- Phone / WhatsApp +49 151 42891177, info@das-automation.com.

## Open items before going live

1. **Hosting provider:** INWX GmbH, Berlin, is now named in `datenschutz.html` / `en/privacy.html` (taken from the domain registration); the owner should confirm that the web space is also at INWX.
2. **Legal review** by a lawyer of: AGB (+ EN translation), privacy policy, Impressum ("Vertreten durch" vs. "Geschäftsführer"; company name spelled with or without a hyphen).
3. **Contact form** only opens the visitor's mail program (`mailto:`). Real sending needs a form service or server script; if one is added, update the privacy policy.
4. **Data-sheet inconsistencies** copied as-is; the owner must confirm:
   - Premium: the 140 Nm E40 and Ø31.75 rows have `…0720…` item numbers.
   - Inverter: "SI 400V" models listed with 230 V; 80/120 Nm item numbers look swapped (`12XX` / `08XX`).
   - Economy: name says 24 U/min, table says 20.
   - Professional: release version marked "N.A." in the data sheet, shown as "auf Anfrage".
   - ACUD control unit: the "Inverter Schuko" row duplicates the normal Schuko item numbers.
5. **Unverified copy I added:** short service descriptions, service process steps, "4 Antriebslinien" / "5 Service-Leistungen" figures.
6. Roller-shutter and high-speed door drives are named but have **no product pages or data** yet.
7. The "News" link was removed from the footer; there's no news page.
8. Possible improvement: convert JPGs to WebP; the Professional and Inverter photos are low resolution.

## How to verify changes (Windows)

The built-in browser pane can't open `file://` pages, so use headless Edge via the scripts in `tools/`:

```powershell
# All local links and images on all pages (exit code 1 if anything is broken)
powershell -File tools\check-links.ps1

# Full-page screenshot (desktop 1280 px; add -Width 390 for phone)
powershell -File tools\screenshot.ps1 -Page index.html -Out $env:TEMP\shot.png
```

For pages with the slider or scroll animations, the script waits a few seconds (virtual time) so the content is visible. Opening a page for the owner: `Start-Process <path>`.

## Git

- Commit messages so far are in German. Push to `origin main` (owner's private repo; `gh` is logged in as `OliverDegen`).
- The commit author uses the GitHub noreply address (configured locally in this repo); keep it that way.
- The owner says "in GitHub speichern" when they want a commit + push.
