# Iteration 2 — Review of the Bolt.new first output and corrections

**Input:** Bolt.new output from `prompts/01_initial_bolt_prompt.md` (commit `8f0e812`, unmodified).
**Review method:** manual line-by-line reading of every file, author's native-speaker check of Kazakh/Russian, headless-Chrome screenshots at 375 / 800 / 1000 / 1100 / 1280 / 1440 px, `php -l`, `curl` against `contact.php`, Playwright tests (`tests/e2e_test.py`).

## What Bolt did well
- Followed the required structure exactly; no React/Vite in the final files (risk R-2 did not materialise in code, only as leftover boilerplate).
- Correct `lang`, UTF-8, `hreflang`, skip link, `aria-expanded`, `aria-live`, reduced-motion CSS.
- Language switcher keeps `#section` (AC-03) and works without JS.
- No invented achievements; English content matches the prompt.

## Defects found and fixed

| ID | Severity | Defect | Evidence | Fix (commit) | Linked |
|---|---|---|---|---|---|
| D-01 | Medium | Header wraps onto two rows between 768 and ~1150 px; language switcher drops below nav and overflows the 64 px header. Cause: `.site-nav` was `display:block`, so the list and switcher stacked. | Screenshot at 1000 px (Kazakh labels are longest) | `.site-nav` → flex row; burger menu used below 1100 px (`667166a`) | NFR-01, AC-04 |
| D-02 | High | KBTU abbreviation in Kazakh given as «ҚБЖМ» (nonexistent) and name «Қазақ-Британ…» instead of the official «Қазақстан-Британ техникалық университеті (ҚБТУ)». | `kk/index.html` title, hero, education | Replaced everywhere (`5e85c96`) | NFR-08, R-1 |
| D-03 | High | Fencing translated as «Сайыс» (= contest/competition) — misleading. | Interests chips, KK | «Семсерлесу» (`5e85c96`) | R-1, R-3 |
| D-04 | High | Kazakh validation message «Атаңызды жазыңыз» means "write your grandfather"; correct is «Атыңызды жазыңыз». | `main.js` i18n.kk.name | Fixed (`5e85c96`) | AC-09 |
| D-05 | Low | Kazakh terminology calques: реестрлер, IP-адресация, маршрутизация, таралымдар, нормалау, программалау, «өзін-өзі басқару»; awkward intro sentence. | KK page | Replaced with standard terms (тізілімдер, IP-адрестеу, маршруттау, үлестірімдер, қалыпқа келтіру, бағдарламалау, студенттік үкімет) | NFR-08 |
| D-06 | Medium | Chooser page contained `og:image` / `twitter:image` meta pointing to `bolt.new/static/og_default.png` — third-party asset, wrong preview image. | `index.html` lines 12–14 | Removed (`6d753d4`) | NFR-04 |
| D-07 | Low | Leftover Vite starter: `package-lock.json` (vite devDependency), `.bolt/`, Vite `.gitignore`. Unused packages. | file list | Removed; new `.gitignore` excludes `config.php` (`6d753d4`) | NFR-07, T4 |
| D-08 | Medium | Form treated any HTTP 200 as success, regardless of server result; no rate-limit message. | `main.js` fetch `.then` | Parse JSON, require `ok:true`; localized 429 message (`d8d6242`) | AC-10 |
| D-09 | Low | Role line "IT & Engineering student" did not name the real major (content accuracy; came from my own prompt). | hero, titles | "Information Systems student at KBTU" in all languages (`5e85c96`) | FR-03, R-3 |
| D-10 | Low | JS written in ES5 style (`var`, `Array.prototype.forEach.call`) contrary to AGENTS.md conventions. | `main.js` | Refactored to ES6 (`d8d6242`) | NFR-07 |
| D-11 | High | No backend and no server config: form could never succeed, no HTTPS redirect, no custom 404, no security headers. (Expected — backend was intentionally left for iteration 2.) | — | `contact.php`, `schema.sql`, `config.example.php`, `.htaccess` (`1e60b09`) | FR-10, FR-12, NFR-05 |

## Defects found during deployment (2026-12-04/05)

| ID | Severity | Defect | Evidence | Fix | Linked |
|---|---|---|---|---|---|
| D-12 | High | Contact form returned `500` with an **empty body** on the live site. Root cause: `config.php` created in macOS TextEdit contained typographic quotes (‘ ’), a PHP parse error inside `require`, which killed the script before any JSON was sent. Reproduced locally (same headers, `Content-Length: 0`). | DevTools Network screenshot; local reproduction | Config recreated as plain text; `contact.php` now wraps `require` in `try/catch (Throwable)` and checks `is_array($config)` → always answers JSON `server_error` | FR-10, AC-10 |
| D-14 | High | After D-12 the form still answered `{"ok":false,"code":"server_error"}`. A temporary diagnostic script (`tools/diag.php`, prints each step, never the password) showed `SQLSTATE[HY000] [1044] Access denied … to database 'if0_43606317_XXX'`: the `db_name` still contained the template placeholder `XXX` (the panel shows the same pattern), and the database had not been created yet. | diag.php output screenshot | Database created in the panel, table created from `schema.sql`, real name put in `config.php`; `diag.php` deleted from the server immediately after use | FR-10, AC-10 |
| D-13 | Low | macOS `.DS_Store` files were uploaded to `htdocs` with the site files (they reveal file names). | FileZilla listing | Deleted from server; `.htaccess` now denies `.DS_Store`; already in `.gitignore` | NFR-05 |

## Open items (to verify on the deployed site)
- TC-16 (custom 404) can only pass on Apache — fails on `php -S` locally (returns 200). Verify after deploy.
- ~~`hreflang` links are relative~~ → absolute `https://aibyn.infinityfree.io/…` + canonical added after the subdomain was created.
- Contact form DB insert and rate limit — verify on InfinityFree MySQL.
