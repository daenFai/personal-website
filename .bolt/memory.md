# Project memory

## Product intent & audience

- Personal trilingual (kk/ru/en) static profile site for "Aibyn", IT & Engineering student at KBTU (Almaty), focused on data, blockchain, security.
- Audience: recruiters, peers, university contacts; visitors choose language via chooser page or header switcher.
- Content is fixed by the user's English master copy; translations must be faithful with no invented achievements, numbers, employers, or placeholder text.

## Brand personality & voice

- Bright, modern, professional. First-person, honest, no exaggeration.
- All user-facing strings (form validation, errors, UI) localized per page language; Kazakh in literary Cyrillic.

## Visual design & UX direction

- Palette: primary blue `#1E5EFF`, deep navy `#0B1B3F`, white `#FFFFFF`, light grey `#F3F5F9`, grey text `#4B5563`, accent cyan `#38BDF8` — all as CSS custom properties (including spacing).
- System font stack only (`system-ui, -apple-system, "Segoe UI", Roboto, ...`); no external fonts/CDNs/analytics.
- Hero: slowly moving animated blue gradient, large greeting, role line with typing/gradient-underline animation, two CTAs, SVG "A" monogram in glowing circle (no photo).
- Patterns: alternating white/light-grey sections; cards with soft shadows + hover lift; education as vertical timeline; subjects as responsive grid (4/2/1 cols); interests as SVG icon chips; plans as three highlighted cards.
- Interactions: IntersectionObserver scroll-spy nav highlighting + fade-up scroll reveal; back-to-top button; burger menu ≤767px (aria-expanded/aria-controls, closes on link click and Esc); sticky header with monogram + name.
- Mobile-first, 320–1920px, no horizontal scroll.
- WCAG 2.1 AA: semantic landmarks, one h1/page, skip link, :focus-visible outlines, ≥4.5:1 contrast, aria-labels on icon links, form labels, aria-describedby/aria-live for errors, honeypot field `website`.
- All animations disabled under `prefers-reduced-motion: reduce`.

## Decisions, constraints & rationale

- Target hosting: InfinityFree / Apache — pure static HTML/CSS/JS, no Node.js; dev server (if any) is preview-only, final files standalone.
- No inline `<script>` or `onclick=`; single shared `assets/js/main.js` with `defer`; single `assets/css/style.css`.
- UTF-8 everywhere; Kazakh letters (ә ғ қ ң ө ұ ү һ і) must render correctly.
- File structure fixed: `/index.html` (chooser), `/en|ru|kk/index.html`, `/404.html`, `assets/{css,js,img}` + `favicon.svg`, `README.md`.
- Language persistence: `localStorage.lang`; chooser auto-redirects unless `?choose=1`; header switcher (ҚАЗ|РУС|ENG) preserves `location.hash` across languages via JS, plain hrefs work without JS; footer "change language" link → `/?choose=1`; current lang marked with `aria-current="true"`.
- Shared section IDs across all languages: home, education, subjects, projects, activities, interests, plans, contact; correct `lang` attr, translated title/description, `hreflang` alternates.
- Contact form: client-side validation (required, valid e-mail, message 10–2000 chars), localized errors; valid submit → `fetch` POST to `/contact.php` (backend user-supplied later); failure shows localized LinkedIn suggestion. Hidden honeypot `website`.
- Privacy statement under form: no cookies/trackers, language choice in browser only, form data server-stored briefly for reply, deletion via LinkedIn.
- External links: `target="_blank" rel="noopener noreferrer"`. GitHub: https://github.com/daenFai · LinkedIn: https://www.linkedin.com/in/aibynkabdygali
- Footer: © 2026 Aibyn · "Built with HTML, CSS and JavaScript" · change-language link.

## Open questions & assumptions

- `/contact.php` intentionally not created; user will write it later — until then valid submissions show the fallback error.
- Assume the trilingual site structure and content are final as specified; any content additions require user-provided facts.