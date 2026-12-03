# Aibyn — personal website (Қазақша · Русский · English)

Trilingual personal website built for KBTU Software Engineering TSIS #01 through a documented vibe-coding workflow (Bolt.new + Claude), hosted on InfinityFree.

- **Live site:** https://_(your-subdomain)_.freedev.app _(fill after deployment)_
- **Stack:** HTML5, CSS3, vanilla JavaScript, PHP 8 + MySQL (contact form). No frameworks, no build step.

## Run locally
```bash
python3 -m http.server 8000     # static preview
# or, to test the contact form:
php -S localhost:8000
```
Open http://localhost:8000/

## Deploy (InfinityFree)
1. Create a hosting account + free subdomain, enable free SSL.
2. Upload site files into `htdocs/` (File Manager or FTP).
3. Create a MySQL database, run `docs/schema.sql`, copy `config.example.php` → `config.php` on the server and fill in credentials.
4. Open the HTTPS URL and run the deployed-site tests from `docs/`.

## Documentation
- `docs/01_requirements.md` — requirements, user stories, backlog
- `docs/02_content_privacy.md` — content inventory, privacy & ethics
- `docs/03_design.md` — sitemap, wireframes, architecture, decisions
- `diagrams/` — Mermaid UML sources
- `AGENTS.md` — instructions for AI agents
- `ai-evidence/` — AI prompts and responses

## Licence
Code: MIT. Personal texts and images: © 2026 Aibyn, all rights reserved. Icons: Simple Icons (CC0).
