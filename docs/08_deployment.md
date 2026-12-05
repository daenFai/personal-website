# T8. Deployment and Launch

| Item | Value |
|---|---|
| Public URL | https://aibyn.infinityfree.io/ |
| Hosting | InfinityFree free plan, free subdomain `aibyn.infinityfree.io`, Apache + PHP 8 + MySQL, free SSL |
| Upload method | FTP (FileZilla, FTPS/TLS) to `htdocs/`; `config.php` created on the server only |
| Launch date | 2026-12-04 (site online), 2026-12-05 (contact form fixed, HSTS enabled) |
| Release | Git tag `v1.0` on `main`, commit {{COMMIT}} |
| Repository | https://github.com/daenFai/personal-website |
| Vibe-coding platform | Bolt.new (free tokens) — first version + agentic review |

## Release contents (uploaded to `htdocs/`)
`index.html`, `404.html`, `kk/`, `ru/`, `en/`, `assets/` (CSS, JS, favicon), `contact.php`, `.htaccess`, server-only `config.php`.
Not uploaded: `docs/`, `diagrams/`, `prompts/`, `ai-evidence/`, `tests/`, `.git/` — and `.htaccess` additionally denies `.md`, `.sql`, `.mmd`, `.log`, `.DS_Store`, `config*.php` if uploaded by mistake.

## Deployment steps performed
1. Created InfinityFree hosting account `if0_…` and subdomain; issued free SSL certificate.
2. Created MySQL database, ran `docs/schema.sql` in phpMyAdmin (table `messages`).
3. Uploaded the release with FileZilla (FTPS) into `htdocs/`; removed default placeholder files and accidental `.DS_Store`.
4. Created `config.php` in the InfinityFree File Manager editor (plain text) with DB credentials and IP salt.
5. Ran the deployed-site checks (`tests/e2e_test.py https://aibyn.infinityfree.io` + manual MT-01…MT-12).
6. Enabled HSTS in `.htaccess` after HTTPS was confirmed.

## Launch evidence (screenshots)
{{SCREENSHOTS}}

## Hosting incidents and limitations
- **InfinityFree outage (risk R-4 materialised).** On 2026-12-03 the InfinityFree control panel was down (status page: incident opened 09:51 UTC, re-occurred 12:34 UTC). File Manager failed with "failed to upload" and FTP returned `530 Login authentication failed` with correct credentials. Mitigation from the risk plan worked: the source was safe on GitHub, the deployment was moved to 2026-12-04, and the work continued on the report in the meantime.
- **DNS propagation.** The panel warns that a new subdomain can take up to 72 h to resolve everywhere; the "View Website" button in the panel showed a cached placeholder while the site already opened directly in the browser.
- **Bot-protection script.** InfinityFree injects a JavaScript cookie check (`aes.js`) and redirects first-time visitors (`/en/` → `/en/?i=1`). It costs about 1 s on the first visit (Lighthouse "avoid multiple page redirects"), drops a `#section` hash on a first-visit deep link, and tools that do not run JavaScript (e.g. `curl`, some validators) may receive the challenge page instead of the site.
- **No PHP `mail()`.** The free plan does not reliably send e-mail, so contact messages are stored in MySQL and read in phpMyAdmin (design decision D-5).
- **Free-plan limits.** Daily hit limits and occasional slowness are possible; the site is static apart from one small PHP endpoint, so load is minimal.
- **Rate limit on shared IPs** — see known limitation in `03_design.md` (review #3).
