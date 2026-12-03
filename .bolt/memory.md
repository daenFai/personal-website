# Project memory

## Product intent & audience

- Trilingual (Kazakh / Russian / English) personal website ("Aibyn") built for a university Software Engineering assignment.
- Requirements are ID-tracked (FR-xx, NFR-xx, AC-xx) in `docs/01_requirements.md`; privacy rules in `docs/02_content_privacy.md`, design decisions in `docs/03_design.md`, conventions in `AGENTS.md`, already-fixed defects in `docs/04_defects_iteration2.md` (do not re-report those).
- Single maintainer; reviewed as read-only (code review workflow, no file modifications).

## Brand personality & voice

- Clean, professional student portfolio tone; localized copy in all three languages, including form validation messages and 404 page.

## Visual design & UX direction

- Hand-written CSS with design tokens (`assets/css/style.css`), no frameworks, no CDNs, no build step, system fonts, local SVG favicon.
- Animated cyan/blue gradient hero + language chooser; sections include 8 subjects, interests (inline SVG icons), timeline, contact form.
- Interactions: burger menu (aria-expanded, Escape closes and restores focus), scroll reveal (`.reveal` → `.is-visible`), active-section highlighting, `?choose=1` chooser bypass, `hashchange`-aware switcher links, to-top button.
- Accessibility focus: skip link first focusable, `aria-live` status region, `prefers-reduced-motion` respected; known weak spots: cyan focus outline (~2.2:1) and hero text over cyan gradient band (~2.1:1).
- Responsive target: 320–1920 px, WCAG 2.1 AA.

## Decisions, constraints & rationale

- Hosting: InfinityFree free plan — Apache + PHP 8 + MySQL, no Node.js; static HTML/CSS/vanilla JS only, no build step, no frameworks, no CDNs.
- Security posture in `contact.php`: POST-only, origin check (CSRF), honeypot, server-side validation mirroring client, PDO prepared statements, `utf8mb4`, generic error responses, salted IP-hash rate limiting (3 per 10 min), no secrets in repo; 405 with `Allow: POST`.
- `.htaccess`: HTTPS redirect, security headers (no `unsafe-inline` CSP, so no inline JS), `Options -Indexes`, blocks md/sql/mmd/log files, 7-day static caching; no HSTS yet (waiting on confirmed HTTPS before enabling).
- Architecture promises progressive enhancement (design doc §3), but `.reveal` hidden state is currently pure-CSS — JS-gating via an `html.js` class is the agreed fix direction.
- Known accepted limitations: TOCTOU in rate limiter and shared `REMOTE_ADDR` behind InfinityFree proxy may under-enforce or over-block; honeypot label intentionally untranslated ("Website" in all languages).
- Large inline SVG duplication across the three language pages is tolerated; optional improvement is a same-origin SVG sprite (`/assets/img/icons.svg` + `<use>`).

## Open questions & assumptions

- NFR-01 (no horizontal scroll 320–1920 px), NFR-09 (cross-browser), and Lighthouse/WAVE scores unverified — need a real browser.
- Whether InfinityFree free plan honors `Header always set` (mod_headers) and custom `ErrorDocument 404` — deploy-time only.
- `hreflang` alternates use relative URLs pending the final deployment subdomain; convert to absolute after deploy.
- Leftover `package-lock.json` contradicts defect log D-07 — confirm whether removal was intended or the log entry should be corrected.
- Asset URLs lack cache-busting `?v=` parameter; confirm whether maintainers want versioning.