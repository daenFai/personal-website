# Aibyn — Personal Website

A trilingual (Kazakh, Russian, English) static personal website built with plain HTML5, CSS3 and vanilla JavaScript (ES6). No frameworks, no build step, no external dependencies.

## Files

```
index.html              Language chooser page
en/index.html           English one-page profile
ru/index.html           Russian one-page profile
kk/index.html           Kazakh one-page profile
404.html                Trilingual error page
assets/css/style.css    Shared stylesheet
assets/js/main.js       Shared script
assets/img/favicon.svg  "A" monogram favicon
```

## Run locally

Any static file server works. For example, with Python:

```
python3 -m http.server 8000
```

Then open http://localhost:8000. You can also simply open `index.html` in a browser directly from disk — everything works from `file://` too.

## Deploy (InfinityFree / Apache shared hosting)

1. Upload the whole folder contents (with subfolders `en/`, `ru/`, `kk/`, `assets/`) to the web root (`htdocs` on InfinityFree).
2. Make sure `index.html` and `404.html` are at the root.
3. In your hosting control panel, set the custom 404 page to `/404.html`.

No PHP, Node.js or database is required. The contact form posts to `/contact.php` (to be added later); until then it shows a localized error suggesting LinkedIn.

## How it works

- **Language chooser** — clicking a language saves it to `localStorage` under the key `lang` and opens that language page. On later visits, the chooser redirects automatically unless the URL contains `?choose=1`.
- **Language switcher** — the header of each page has ҚАЗ | РУС | ENG links. With JavaScript they keep the current `#hash` and update `localStorage`; without JavaScript they still work as plain links.
- **Accessibility** — skip-to-content link, semantic landmarks, `aria-expanded` burger menu, visible focus outlines, scroll-reveal animations disabled under `prefers-reduced-motion: reduce`.
