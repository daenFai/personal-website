# T6. Testing, Security and Quality

**System under test:** https://aibyn.infinityfree.io (InfinityFree, Apache + PHP 8 + MySQL) and local copy (`php -S`).
**Automated:** `tests/e2e_test.py` (Playwright, headless Chromium) — 17 checks mapped to acceptance criteria.
**Manual:** cross-browser, mobile device, Lighthouse/validators, security probes, user test with another person.

Result legend: **PASS** · **FAIL** · **FIXED** (failed, defect logged, fixed, re-tested and passed).

## 1. Test cases

### 1.1 Automated (tests/e2e_test.py)

| Test | Area | What is checked | AC / NFR | Local (php -S) | Deployed |
|---|---|---|---|---|---|
| TC-01 | Language | Chooser shows Қазақша / Русский / English | AC-01 | PASS | {{TC-01}} |
| TC-02 | Language | Saved language redirects; `?choose=1` shows chooser | AC-02 | PASS | {{TC-02}} |
| TC-03 | Language | `/en/#education` → РУС keeps `#education` | AC-03 | PASS | {{TC-03}} |
| TC-04 | Language | Switcher visible, current language marked (`aria-current`) on all 3 pages | AC-04 | PASS | {{TC-04}} |
| TC-05 | i18n | `lang`, UTF-8, translated `<title>`; Kazakh letters render | NFR-08 | PASS | {{TC-05}} |
| TC-06 | Content | Education (2 items) and ≥ 8 subjects in all languages | AC-05, AC-06 | PASS | {{TC-06}} |
| TC-07 | Links | All `target=_blank` links have `rel=noopener` | AC-07 | PASS | {{TC-07}} |
| TC-08 | Forms | Empty submit → Kazakh error, no request sent | AC-09 | PASS | {{TC-08}} |
| TC-09 | Forms | Invalid e-mail → Russian error | AC-09 | PASS | {{TC-09}} |
| TC-10 | Forms | Valid submit → localized success or graceful error | AC-10 | PASS (graceful error, no DB locally) | {{TC-10}} |
| TC-11 | Privacy | Privacy statement on all 3 pages | AC-11 | PASS | {{TC-11}} |
| TC-12 | Responsive | No horizontal scroll at 320 / 375 px, all languages | AC-12, NFR-01 | PASS | {{TC-12}} |
| TC-13 | Navigation | Burger opens; tapping a link closes it and scrolls | AC-13 | PASS | {{TC-13}} |
| TC-14 | Accessibility | First Tab → skip link with visible outline | AC-14 | PASS | {{TC-14}} |
| TC-15 | Accessibility | Reduced motion: hero animation off, content visible | AC-15 | PASS | {{TC-15}} |
| TC-16 | Error handling | Unknown URL → 404 status + custom trilingual page | AC-16 | FAIL (expected: `php -S` ignores `.htaccess`) | {{TC-16}} |
| TC-17 | Privacy / perf. | No third-party network requests | NFR-04 | PASS | {{TC-17}} |

### 1.2 Manual

| Test | Area | Steps | Expected | AC / NFR | Result |
|---|---|---|---|---|---|
| MT-01 | Deployed / HTTPS | Open `http://aibyn.infinityfree.io/` | Redirect to `https://`, padlock shown | NFR-05 | {{MT-01}} |
| MT-02 | Deployed / security | Open `/config.php` | 403 Forbidden, no content | NFR-05 | {{MT-02}} |
| MT-03 | Forms / backend | Submit valid message on `/ru/` | Success message; row in `messages` table (phpMyAdmin) | AC-10, FR-10 | **FIXED** — 1st attempt: 500 with empty body (D-12, smart quotes in config); 2nd: `server_error` (D-14, placeholder DB name); after fixes: {{MT-03}} |
| MT-04 | Error handling | Submit 4 valid messages within 10 min | 4th → localized "too many messages" (429) | FR-10, R-7 | {{MT-04}} |
| MT-05 | Browser compat. | Open `/kk/` in Safari (macOS) and Firefox | Same layout, switcher and form work | NFR-09 | {{MT-05}} |
| MT-06 | Mobile device | Open site on a real phone (iOS/Android), all 3 languages | Readable, burger menu works, no zoom needed | NFR-01, AC-12 | {{MT-06}} |
| MT-07 | Accessibility / perf. | Lighthouse (Mobile) on `/en/` | Accessibility ≥ 90, Performance ≥ 85 | NFR-03, NFR-06 | {{MT-07}} |
| MT-08 | Markup | W3C HTML validator on `/kk/`, `/ru/`, `/en/` | No errors | NFR-07, NFR-08 | {{MT-08}} |
| MT-09 | Kazakh on host | Read `/kk/` on deployed site | ә ғ қ ң ө ұ ү һ і correct, no «?» or mojibake | NFR-08 | {{MT-09}} |
| MT-10 | Links / assets | Click every nav link, GitHub, LinkedIn, favicon loads | No broken links or missing assets | AC-07 | {{MT-10}} |
| MT-11 | No-JS | Disable JavaScript, open `/en/` | All content visible (review #1) | NFR-03 | PASS (local, headless Chrome) |
| MT-12 | User test | External user completes 5 tasks (see `07_user_test.md`) | ≥ 4 / 5 tasks without help | NFR-02 | {{MT-12}} |

## 2. Traceability: acceptance criterion → test → result

| AC | Requirement | Design element | Code | Test(s) | Result |
|---|---|---|---|---|---|
| AC-01 | FR-01 | Chooser page | `index.html`, `main.js` initChooserButtons | TC-01 | {{TC-01}} |
| AC-02 | FR-01 | localStorage preference | `main.js` initChooserRedirect | TC-02 | {{TC-02}} |
| AC-03 | FR-02 | Hash-preserving switcher | `main.js` initLangSwitcher | TC-03 | {{TC-03}} |
| AC-04 | FR-02 | Header switcher | `{kk,ru,en}/index.html` `.lang-switch` | TC-04 | {{TC-04}} |
| AC-05 | FR-04 | Education timeline | `#education` | TC-06 | {{TC-06}} |
| AC-06 | FR-05 | Subjects grid | `#subjects` | TC-06 | {{TC-06}} |
| AC-07 | FR-08 | External links | `#projects`, `#contact` | TC-07, MT-10 | {{TC-07}} |
| AC-08 | FR-07, FR-09 | Activities, Plans | `#activities`, `#plans` | TC-06 (structure), MT-12 | {{MT-12}} |
| AC-09 | FR-10 | Client validation | `main.js` validate() | TC-08, TC-09 | {{TC-08}} |
| AC-10 | FR-10 | PHP handler + MySQL | `contact.php`, `schema.sql` | TC-10, MT-03, MT-04 | {{MT-03}} |
| AC-11 | FR-11 | Privacy statement | `#contact .privacy` | TC-11 | {{TC-11}} |
| AC-12 | NFR-01 | Mobile-first CSS | `style.css` media queries | TC-12, MT-06 | {{TC-12}} |
| AC-13 | NFR-02 | Burger menu | `main.js` initBurger | TC-13, MT-12 | {{TC-13}} |
| AC-14 | NFR-03 | Skip link, focus styles | `.skip-link`, `:focus-visible` | TC-14 | {{TC-14}} |
| AC-15 | NFR-03 | Reduced motion | `@media (prefers-reduced-motion)` | TC-15 | {{TC-15}} |
| AC-16 | FR-12 | Custom 404 | `404.html`, `.htaccess` ErrorDocument | TC-16 | {{TC-16}} |

## 3. Lighthouse: two runs and why they differ (MT-07)

| Run | Conditions | Performance | Accessibility | Best practices | SEO |
|---|---|---|---|---|---|
| 1 | Normal Chrome profile with crypto-wallet extensions | 58 | 100 | 73 | 100 |
| 2 | Chrome incognito (no extensions), mobile | **97** | **100** | **100** | **100** |

Analysis of run 1 (from the saved Lighthouse JSON): total page weight was only 20 KiB and our `main.js` took 0.09 s, but browser extensions (MetaMask, Phantom and others) injected more than 2 MB of JavaScript into the page, caused all console errors and "deprecated API" warnings, and produced 1.8 s of blocking time. Run 2 without extensions meets NFR-06 (≥ 85) and NFR-03 (≥ 90). The remaining warning in both runs is InfinityFree's bot-check redirect (`/en/` → `/en/?i=N`, about 1 s), a free-hosting limitation outside our code (see `08_deployment.md`).

## 4. Test-script defects found on the live site
The first run against https://aibyn.infinityfree.io stopped at TC-10 and failed TC-03. Both were defects of the **test script**, not of the site:
- TC-10 used `wait_for_function("…")`, which needs `eval()`; our CSP (`script-src 'self'`) blocked it — evidence that the CSP is active. Replaced with a CSS-selector wait.
- TC-03 opened every test in a fresh browser context, so each page hit InfinityFree's first-visit bot check (JS cookie + redirect), which drops `#education`. The suite now uses one shared context (one realistic visitor) and reaches the section by clicking the nav link.
After the fix: **17/17 automated checks passed on the deployed site** (2026-12-05).

## 5. Defects found by testing
See `04_defects_iteration2.md`: D-01…D-11 (review of first output), D-12 (empty 500 on live form, found by MT-03), D-13 (`.DS_Store` uploaded), and agentic-review fixes in `05_agentic_review.md`.

## 6. Security and dependability review

| Topic | Status | Evidence |
|---|---|---|
| HTTPS | Forced by `.htaccess` (301), HSTS enabled after HTTPS confirmed | MT-01 |
| Input validation | Client (`main.js`) **and** server (`contact.php`): required fields, `FILTER_VALIDATE_EMAIL`, length limits, language whitelist | TC-08, TC-09, `curl` → 400 |
| Injection / XSS | PDO prepared statements, no HTML output of user data on the site; CSP `script-src 'self'`, no inline JS | code review, agentic review |
| CSRF / abuse | Same-origin `Origin` check (403), honeypot, rate limit 3 / 10 min with salted IP hash | `curl` → 403; MT-04 |
| Secret handling | DB credentials only in server-side `config.php`; git-ignored; web access denied by `.htaccess`; no passwords in submission | `git ls-files`, MT-02 |
| Authentication | Not used (design decision D-4) | — |
| Graceful failure | Every server error returns JSON; client shows localized error + LinkedIn alternative; broken config no longer gives empty 500 (D-12) | TC-10, MT-03 |
| Backup of source | Full history on GitHub `daenFai/personal-website`, release tag `v1.0`; local clone | repository |
