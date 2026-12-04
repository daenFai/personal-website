# AGENTS.md — instructions for AI coding agents

## Scope
Trilingual (Kazakh / Russian / English) personal website of Aibyn, KBTU student. Static HTML/CSS/JS + one PHP endpoint for the contact form. Hosted on InfinityFree (Apache, PHP, MySQL, no Node.js).
Full requirements: `docs/01_requirements.md` (IDs FR-xx, NFR-xx, US-xx, AC-xx). Design: `docs/03_design.md`.

## Repository map
```
index.html              language chooser
kk/ ru/ en/index.html   one-page profile per language (same structure!)
404.html                trilingual error page
contact.php             form handler (POST → MySQL)
config.example.php      template for DB credentials (real config.php is git-ignored)
.htaccess               HTTPS redirect, security headers, 404
assets/css/style.css    all styles (design tokens at top)
assets/js/main.js       all behaviour
assets/img/             SVG/WebP images
docs/                   requirements, privacy, design, tests, review, report
diagrams/               Mermaid UML sources
prompts/, ai-evidence/  AI workflow records
```

## Commands
- Local preview: `python3 -m http.server 8000` then open http://localhost:8000/ (PHP form will fail locally — expected).
- With PHP locally: `php -S localhost:8000`.
- HTML validation: https://validator.w3.org/ ; accessibility: Lighthouse in Chrome DevTools, WAVE.
- Deploy: upload repo contents (except `docs/`, `diagrams/`, `prompts/`, `ai-evidence/`, `.git/`) into `htdocs/` via InfinityFree File Manager or FTP; create `config.php` on the server only.

- Contact-form troubleshooting on the host: upload `tools/diag.php` to `htdocs/`, open it once, **delete it immediately** (it shows which step fails: config, DB connection, table).

## Conventions
- No frameworks, no build step, no CDNs, no inline JS, no external fonts.
- **Any change to one language page must be applied to all three** (`kk`, `ru`, `en`). Section IDs: `home, education, subjects, projects, activities, interests, plans, contact`.
- CSS: custom properties for colours/spacing; class names in kebab-case, BEM-like (`card`, `card__title`, `card--highlight`).
- JS: ES6, `const`/`let`, no globals except one module-pattern IIFE; feature-detect IntersectionObserver.
- PHP: PDO prepared statements only, `htmlspecialchars` on output, return JSON, never echo raw errors.
- The honeypot field label "Website" is intentionally the same (English) on all three pages: it is hidden from people (`aria-hidden`, off-screen) and only bots see it (review #11).
- Bump the `?v=N` query on `style.css` / `main.js` in all five HTML files whenever CSS or JS changes (cache busting, review #13).
- Never commit secrets. Never add facts about the author that are not in `docs/02_content_privacy.md`.
- Commit messages: `type: short description` (`feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`).

## Acceptance criteria (summary — must stay green)
AC-01…AC-16 in `docs/01_requirements.md`. Key ones: language switch keeps section; works at 320–1920 px; localized form validation; skip link + focus visible; reduced motion respected; custom 404; HTTPS only.
