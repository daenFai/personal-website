# T3. Software Design and UML

## 1. Sitemap

```
/                       Language chooser (Қазақша / Русский / English)
├── /kk/index.html      Kazakh one-page profile
├── /ru/index.html      Russian one-page profile
├── /en/index.html      English one-page profile
│     #home  #education  #subjects  #projects  #activities  #interests  #plans  #contact
├── /contact.php        Form handler (POST only, returns JSON)        [iteration 2]
└── /404.html           Trilingual error page
```

All three language pages use the **same section IDs**, so `/{lang}/#section` always exists in every language.

## 2. Low-fidelity wireframes

### Desktop (≥ 1024 px)
```
+--------------------------------------------------------------------------+
| [A] Aibyn     Home Education Subjects Projects Activities Plans Contact  [KK|RU|EN] |  <- sticky header
+--------------------------------------------------------------------------+
|                                                                          |
|   Hi, I'm Aibyn                                  +-----------------+     |
|   IT & Engineering student at KBTU               |   photo / «A»   |     |  <- hero, animated
|   short intro ...                                |    monogram     |     |     blue gradient
|   [ View projects ]  [ Contact me ]              +-----------------+     |
|                                                                          |
+--------------------------------------------------------------------------+
| EDUCATION                                                                |
|   o KBTU — School of IT & Engineering, major ...   (timeline)            |
|   o High school — Ybyrai Altynsarin village ...                          |
+--------------------------------------------------------------------------+
| SUBJECTS        [card][card][card][card]                                 |
|                 [card][card][card][card]          (4-column grid)        |
+--------------------------------------------------------------------------+
| PROJECTS & SKILLS   [skill chips ...]     [ GitHub profile -> ]          |
+--------------------------------------------------------------------------+
| ACTIVITIES & ACHIEVEMENTS  [card][card][card][card]                      |
+--------------------------------------------------------------------------+
| INTERESTS   [icon chip][icon chip][icon chip] ...                        |
+--------------------------------------------------------------------------+
| PLANS   [Data] [Blockchain] [Security]                                   |
+--------------------------------------------------------------------------+
| CONTACT   LinkedIn  GitHub   |  Name [______]  Email [______]            |
|                              |  Message [______________]  [Send]         |
|   Privacy statement ...                                                  |
+--------------------------------------------------------------------------+
| footer: © 2026 Aibyn · KK RU EN · back to top ↑                          |
+--------------------------------------------------------------------------+
```

### Mobile (≤ 767 px)
```
+--------------------------+
| [A] Aibyn   [KK|RU|EN] ☰ |   <- sticky; ☰ opens full-screen menu
+--------------------------+
|  «A» monogram            |
|  Hi, I'm Aibyn           |
|  intro ...               |
|  [View projects]         |
|  [Contact me]            |
+--------------------------+
| EDUCATION (timeline)     |
+--------------------------+
| SUBJECTS                 |
| [card]                   |   <- 1 column
| [card] ...               |
+--------------------------+
| PROJECTS · ACTIVITIES    |
| INTERESTS · PLANS        |
+--------------------------+
| CONTACT                  |
| Name  [__________]       |
| Email [__________]       |
| Msg   [__________]       |
| [Send]                   |
+--------------------------+
| footer                   |
+--------------------------+
```

## 3. Architecture

**Style:** static multi-page site (one page per language) + one small PHP endpoint. No framework, no build step.

```
Browser ──HTTPS──> InfinityFree (Apache + PHP + MySQL)
                     ├── static HTML/CSS/JS/SVG  (served as files)
                     └── contact.php ──> MySQL table `messages`
```

| Component | Responsibility |
|---|---|
| `index.html` (chooser) | Shows three language buttons; reads/writes `localStorage.lang`; redirects returning visitors |
| `{kk,ru,en}/index.html` | All content for one language; semantic sections; `lang` attribute; `hreflang` links |
| `assets/css/style.css` | Single stylesheet: design tokens (CSS custom properties), layout, components, animations, media queries |
| `assets/js/main.js` | Mobile menu, language switcher (keeps `location.hash`), scroll-reveal (IntersectionObserver), active nav link, form validation + `fetch` submit, back-to-top |
| `assets/js/i18n-messages.js` *(or `data-*` attributes)* | Localized validation / status messages for the form |
| `contact.php` | Accepts POST, validates server-side, honeypot + rate limit, stores to MySQL via PDO prepared statements, returns JSON |
| `config.php` | DB credentials — **not committed** (`config.example.php` in repo) |
| `.htaccess` | Force HTTPS, `ErrorDocument 404`, security headers, UTF-8 charset |

### Navigation
Sticky header with anchor links to sections; smooth scrolling; active link highlighted; on mobile a burger toggles a menu (`aria-expanded`), closed by link click or `Esc`.

### Language-switching mechanism
1. Each page has links `<a href="../kk/" hreflang="kk" lang="kk">ҚАЗ</a>` etc.
2. `main.js` intercepts the click, appends the current `location.hash` (e.g. `#education`), stores the language in `localStorage`, and navigates.
3. Without JavaScript the links still work (go to page top) — progressive enhancement.
4. The chooser page redirects to the saved language only if `localStorage.lang` exists; a "change language" link (`/?choose=1`) bypasses the redirect.

### Storage approach
| Data | Where | Why |
|---|---|---|
| Content | Static HTML files per language | Fast, cacheable, works without JS, correct `lang` per page |
| Language preference | Browser `localStorage` | No cookies/consent banner needed; nothing leaves the device |
| Contact messages | MySQL on InfinityFree via PDO | Keeps the author's e-mail private; InfinityFree's free plan does not reliably support PHP `mail()` |

## 4. Design decisions and trade-offs

**D-1 Separate HTML page per language vs. one page with a JavaScript dictionary**
- Chosen: separate pages (`/kk/`, `/ru/`, `/en/`).
- Pros: correct `<html lang>`, `<title>` and meta per language; works without JS; search engines index each language; no flash of untranslated text.
- Cons: structure duplicated three times — a layout change must be made in three files.
- Mitigation: identical section IDs and class names; a checklist in AGENTS.md; all styling and behaviour in shared CSS/JS.

**D-2 Vanilla HTML/CSS/JS vs. React/Vite**
- Chosen: vanilla, no build step.
- Pros: InfinityFree serves files directly; no `node_modules`; every line is explainable; small page weight.
- Cons: no components — repeated markup (cards) is written by hand; more manual DOM code.

**D-3 System font stack vs. web fonts (Google Fonts)**
- Chosen: system fonts.
- Pros: zero third-party requests (privacy, NFR-04), faster load, guaranteed Kazakh Cyrillic glyph coverage on modern OSes.
- Cons: typography looks slightly different on Windows / macOS / Android.

**D-4 No authentication**
- Chosen: no login area.
- Reason: the brief gives no credit for cosmetic login; real auth needs password hashing, session hardening and a threat model that adds risk without adding required content. No private photos are published, so nothing needs protection.

**D-5 Contact form stored in DB vs. `mailto:` link**
- Chosen: PHP + MySQL.
- Pros: author's e-mail stays hidden; demonstrates input validation and secret handling.
- Cons: author must check messages in phpMyAdmin; adds server code that must be secured.

### Known limitations of the contact form (from agentic review #3)
- The rate limit is COUNT-then-INSERT, not atomic: several parallel requests can exceed 3 messages / 10 min. Accepted — the aim is to slow spam on a personal site, not to enforce an exact quota; a transaction with row locks would add complexity without real benefit.
- If the host's proxy hides the real visitor IP in `REMOTE_ADDR`, all visitors share one hash and the limit becomes global. To be checked on InfinityFree after deployment (record result in the test report).

## 5. Reuse and licences
| Reused item | Licence | Where |
|---|---|---|
| Simple Icons (GitHub, LinkedIn SVG paths) | CC0 1.0 | Contact, footer |
| Lucide icons (if used) | ISC | Section icons |
| Bolt.new generated scaffold | Output owned by user per Bolt/StackBlitz terms; reviewed and edited | Whole project |

## 6. Visual design
- Palette: primary blue `#1E5EFF`, deep navy `#0B1B3F`, white `#FFFFFF`, light grey `#F3F5F9`, mid grey `#6B7280`, accent cyan `#38BDF8`.
- Animations: animated gradient in hero, fade-up scroll reveal, card hover lift, subtle typing or underline effect on the role line. All disabled under `prefers-reduced-motion: reduce`.

## 7. UML
Editable sources in `/diagrams` (Mermaid, render on GitHub automatically):
- `use-case.mmd` — use-case diagram (visitor, author)
- `sequence-language-switch.mmd` — sequence diagram of language switching
- `sequence-contact.mmd` — sequence diagram of contact-form submission
- `component.mmd` — component diagram
