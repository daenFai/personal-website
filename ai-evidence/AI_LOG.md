# AI-use record (source for 03_AI_Evidence.pdf)

Required: ≥ 6 meaningful exchanges covering planning, implementation, testing, debugging, refactoring, review. For each: tool, model (if visible), date, exact prompt, complete response (screenshot or export), output used, problems found, changes made, verification.

| # | Date | Phase | Tool / model | Prompt summary | Output used | Problems found | Changes made | Verified by |
|---|---|---|---|---|---|---|---|---|
| E-01 | 2026-12-03 | Planning | Claude (claude.ai), Claude Opus 5.5 | Analyse assignment PDF, propose plan, stack and list of needed personal info | Plan, 5-deliverable checklist, stack choice (vanilla + per-language pages) | — | Author supplied real personal data | Compared against assignment PDF pages 17–53 |
| E-02 | 2026-12-03 | Planning / design | Claude, Claude Opus 5.5 | Write requirements (FR/NFR/US/AC), content & privacy review, design, UML, Bolt prompt from author's data | `docs/01–03`, `diagrams/*.mmd`, `prompts/01_initial_bolt_prompt.md` | Major/year unknown → marked ⚠ for author to fill | Author supplied: Information Systems, 3rd year | Author reviewed every claim |
| E-03 | 2026-12-03 | Implementation | Bolt.new (Standard mode), model: _(write if shown)_ | Initial prompt `prompts/01_initial_bolt_prompt.md` (screenshots `screenshots/E03_*`) | Whole first version (commit `8f0e812`) | D-01…D-10 (see `docs/04_defects_iteration2.md`) | Fixed in commits `6d753d4`…`d8d6242` | Screenshots at 6 widths, native-speaker review, Playwright |
| E-04 | 2026-12-03 | Review + debugging + refactoring | Claude, Claude Opus 5.5 | Review Bolt output against requirements; fix defects; write contact.php, .htaccess, Playwright tests | Corrections, backend, `tests/e2e_test.py` | Local 404 test fails on php -S (not a defect, Apache-only) | — | 16/17 automated checks pass locally; `curl` checks of contact.php (405/400/403/200/500) |
| E-05 | | Debugging | | | | | | |
| E-06 | | Refactoring | | | | | | |
| E-07 | | Agentic review | | | | | | |

> Keep screenshots of each exchange in `ai-evidence/screenshots/`.
