# T7. Agentic Review

**Agent:** Bolt.new (Standard mode), new project imported from GitHub `daenFai/personal-website` at commit "docs: prompt for Bolt.new agentic code review (T7)".
**Instruction:** `prompts/02_bolt_agentic_review_prompt.md` — read-only review against requirements, security, accessibility, maintainability, i18n. The agent was told not to modify files.
**Evidence:** `ai-evidence/screenshots/E05_00…E05_13` (import, exact prompt, full answer).
**Verification method:** each finding checked by the author in the code (`git ls-files`, `grep`), by computing WCAG contrast ratios, by headless Chrome with JavaScript disabled, and by re-running `tests/e2e_test.py`.

## Agent's overall verdict (paraphrased)
All FR-01…FR-13 implemented, three language pages structurally identical, `contact.php` well hardened; 14 findings, top risks: no-JS blank page, hero contrast, rate-limit reliability.

## Decisions on every finding

| # | Finding (agent) | Sev. | Verification by author | Decision | Change |
|---|---|---|---|---|---|
| 1 | `.reveal` has `opacity:0` in CSS; without JS all cards stay invisible | Medium | **Confirmed**: Chrome with JS disabled → computed opacity 0, sections blank | **Corrected** — agent's fix (add `js` class from `main.js`) would flash content and then hide it, because `main.js` is `defer`; inline script is forbidden by our CSP. Used `<noscript><link href="noscript.css"></noscript>` instead | `assets/css/noscript.css`, 3 language pages. Re-test: opacity 1 without JS |
| 2 | White hero text over cyan `#38BDF8` gradient stop ≈ 2.1:1 | Medium | **Confirmed**: computed 2.14:1. Agent's proposed colour `#0284C7` computed **4.10:1 — still fails 4.5:1** | **Corrected** — used `#0369A1` (5.93:1) instead of the agent's colour | `style.css` `--gradient-hero` |
| 3 | Rate limit COUNT-then-INSERT is not atomic; `REMOTE_ADDR` may be a shared proxy IP | Medium | Race is real but impact is a few extra messages; proxy IP cannot be checked locally | **Partly accepted** — no transaction (over-engineering for spam slowing); limitation documented, proxy behaviour to be tested on InfinityFree | comment in `contact.php`; `docs/03_design.md` "Known limitations" |
| 4 | No HSTS header | Low | Confirmed | **Accepted, deferred** — add only after HTTPS is confirmed on the live subdomain (HSTS is hard to undo), as the agent itself advised | after deployment |
| 5 | `package-lock.json` still in repo, contradicts D-07 | Low | Our code did not contain it (`git ls-files` before import → not tracked). Investigation showed that **Bolt itself auto-committed** `package-lock.json`, `.bolt/memory.md` and bolt.new `og:image` tags to GitHub on import (commits `3eeeaf1`, `00495cf`, `d8ee5cc`), i.e. the agent reported a defect it had introduced | **Rejected** as a code finding; the agent's side effect was removed in merge `b73a718` and both paths added to `.gitignore` | merge `b73a718` |
| 6 | Burger `aria-label` always "Open menu" | Low | Confirmed | **Accepted** | `data-label-open/close` + `main.js`; re-test: label «Закрыть меню» when open |
| 7 | Default focus outline cyan ≈ 2.1:1 on white | Low | Confirmed: 2.14:1 vs primary 5.12:1 | **Accepted** | `:focus-visible` uses `--color-primary` |
| 8 | Server per-field validation codes ignored by client | Low | Confirmed | **Accepted** | `main.js` maps `fields[]` to localized errors |
| 9 | `hreflang` relative URLs | Low | Already open item in `04_defects_iteration2.md` | **Accepted, deferred** (needs subdomain) | after deployment |
| 10 | 404 language nav `aria-label` English-only | Low | Confirmed | **Accepted** (label). Chooser subtitle kept: it is a list of proper names/keywords, identical in all languages | `404.html` |
| 11 | Honeypot label "Website" untranslated | Low | Confirmed, intentional | **Accepted as documentation** | note in `AGENTS.md` |
| 12 | Inline SVG icons duplicated in 3 pages → move to SVG sprite | Low | True duplication | **Rejected** — per-language pages are a deliberate design decision (D-1); icons never change; a sprite adds a request and `<use>` cross-file quirks, while NFR-07 is met by the checklist in `AGENTS.md` | none |
| 13 | CSS/JS cached 7 days without version param | Low | Confirmed | **Accepted** | `?v=2` on all 5 pages; rule in `AGENTS.md` |
| 14 | Origin host comparison case-sensitive | Low | Confirmed (harmless in practice) | **Accepted** | `strtolower()` both sides |

**Summary:** 9 accepted (6, 7, 8, 10, 11, 13, 14 now; 4, 9 after deployment), 3 corrected or partly accepted (1, 2, 3), 2 rejected (5 false positive, 12 design trade-off).

## Effect on tests
`tests/e2e_test.py`: 16/17 pass locally before and after (TC-16 needs Apache). Additional manual checks: no-JS opacity 0 → 1; burger label toggles; contrast ratios recomputed.

## Incident: the agent changed the repository without being asked
Although the prompt said "do not modify any files", importing the repo into Bolt created three commits on GitHub that re-introduced fixed defects D-06 (third-party og:image meta) and D-07 (Vite/Bolt leftovers). This was detected when `git push` was rejected (`fetch first`), inspected with `git log main..origin/main` and `git diff --stat`, and resolved by a merge that kept our version of `index.html` and deleted the files. Lesson: an agent with write access to the repository is a risk even in a "read-only" task — give it the least privilege needed (read-only access or a fork) and review the remote history after every agent session.

## What this taught me about the agent
- It found real accessibility problems I missed (no-JS state, contrast), which shows the value of a second reviewer.
- It also produced a false positive (#5) from its own environment and a fix that did not meet the requirement it cited (#2). Agent output must be verified, not applied automatically — the "Apply fix" buttons Bolt offered were not used.
