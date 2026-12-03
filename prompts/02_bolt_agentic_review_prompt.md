# Prompt 2 for Bolt.new — agentic code review (T7)

> Use AFTER the repository is on GitHub. Open the repo in Bolt
> (bolt.new → "Import from GitHub", or open `https://bolt.new/~/github.com/daenFai/personal-website`).
> Paste everything between the lines as ONE message. Screenshot the prompt and the full answer.
> Do NOT let Bolt change files in this step — we only want findings, then the author verifies each one.

---

Act as a senior code reviewer. **Do not modify any files.** Only read the repository and produce a review report.

## Context
This is my trilingual (Kazakh / Russian / English) personal website for a university Software Engineering assignment.
- Requirements with IDs (FR-xx, NFR-xx, AC-xx): `docs/01_requirements.md`
- Privacy rules: `docs/02_content_privacy.md`
- Architecture and design decisions: `docs/03_design.md`
- Agent conventions and repository map: `AGENTS.md`
- Already fixed defects (do not report these again): `docs/04_defects_iteration2.md`

## Constraints
- Hosting: InfinityFree free plan (Apache + PHP 8 + MySQL, no Node.js). Static HTML/CSS/vanilla JS, no build step, no frameworks, no CDNs.
- Files to review: `index.html`, `404.html`, `kk/index.html`, `ru/index.html`, `en/index.html`, `assets/css/style.css`, `assets/js/main.js`, `contact.php`, `.htaccess`, `docs/schema.sql`.

## Review the code against
1. **Requirements** — is every FR / NFR / AC actually implemented? Any missing or partially implemented?
2. **Security** — input validation, injection, XSS, CSRF, secret handling, HTTP headers, rate limiting, error disclosure, `.htaccess` rules.
3. **Accessibility** — WCAG 2.1 AA: semantics, headings, contrast, keyboard, focus, ARIA usage, reduced motion, form errors.
4. **Maintainability** — duplication, naming, dead code, consistency between the three language pages, CSS organisation.
5. **Internationalisation** — consistency of structure and terminology across KK/RU/EN, missing translations, metadata.

## Output format
A numbered table with columns:
`# | Category | Severity (High/Medium/Low) | File:line | Finding | Requirement ID | Suggested fix`

Then a short summary: top 3 risks and anything you are unsure about. Be concrete; do not invent problems — if something is fine, say so.

---
