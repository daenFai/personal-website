# T1. Requirements Baseline and Agile Plan

**Project:** Aibyn — trilingual personal website (KK / RU / EN)
**Author:** Aibyn, KBTU, School of Information Technology and Engineering
**Course:** Software Engineering — TSIS #01
**Version:** 1.0 (baseline, 2026-12-03)

---

## 1. Context

### 1.1 Target audience
| Audience | What they want |
|---|---|
| A-1 Teachers and KBTU staff | Check the student's education, completed subjects and engineering skills |
| A-2 Recruiters / internship mentors (data, blockchain, security) | Get a quick picture of skills, projects and contact links |
| A-3 Hackathon / case-competition teammates and organisers | See interests, experience and how to reach the author |
| A-4 Classmates, family, local community (KK / RU speakers) | Read about the author in their own language |

### 1.2 User goals
- G-1 Understand who Aibyn is within 10 seconds of opening the site.
- G-2 Read the full profile in Kazakh, Russian or English.
- G-3 Find education, subjects, projects and plans without scrolling through unrelated content.
- G-4 Reach Aibyn through professional channels without exposing private data.

### 1.3 Scope (in)
One-page profile per language, a language-choice entry page, a contact section with professional links and a validated contact form, a privacy statement, a custom 404 page, responsive layout, animations that respect user motion preferences.

### 1.4 Exclusions (out of scope)
- Authentication and private areas (optional in the brief; excluded to avoid a weak threat model — see design decision D-4).
- Blog / CMS, comments, analytics or tracking scripts.
- Publication of grades, phone number, home address, ID numbers or documents.
- Paid hosting, paid domains, paid AI subscriptions.

### 1.5 Constraints
| ID | Constraint |
|---|---|
| C-1 | Hosting: InfinityFree free plan + free subdomain, HTTPS. No Node.js runtime on the server — only static files and PHP/MySQL. |
| C-2 | Initial code generated with Bolt.new (free tokens only). |
| C-3 | Deadline: 2026-12-06 23:59 (Asia/Almaty). |
| C-4 | Individual work; author must be able to explain every line. |
| C-5 | Content must be truthful; no fabricated achievements. |

### 1.6 Risks
| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R-1 | Machine translation into Kazakh is inaccurate | High | High | Manual review by the author (native KK/RU speaker); glossary of terms |
| R-2 | Bolt.new generates a React/Vite project that is hard to host on InfinityFree | Medium | Medium | Prompt explicitly requires vanilla HTML/CSS/JS with no build step |
| R-3 | AI invents achievements or details | Medium | High | Line-by-line content review against content inventory (T2) |
| R-4 | InfinityFree outage or slow SSL activation | Medium | High | Deploy by Dec 5, keep source backup on GitHub, record limitation |
| R-5 | Oversharing personal data | Low | High | Privacy classification table (T2) |
| R-6 | Free Bolt tokens run out | Medium | Medium | Detailed first prompt; later edits done locally |
| R-7 | Contact form abused for spam | Medium | Low | Honeypot field, server-side validation, length limits, rate limit |

---

## 2. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The entry page (`/`) shall let the visitor choose Kazakh, Russian or English and shall remember the choice for the next visit. | Must |
| FR-02 | Every main page shall show a language switcher; switching shall open the same section in the selected language. | Must |
| FR-03 | The home (hero) section shall show the author's name, a one-line role and a short introduction. | Must |
| FR-04 | The education section shall present KBTU, the School of IT and Engineering, the major and the previous high school. | Must |
| FR-05 | The subjects section shall list at least 8 completed subjects with an accurate one-sentence description each. | Must |
| FR-06 | The site shall present hobbies and interests. | Must |
| FR-07 | The site shall present achievements and extracurricular activities (student government, volunteering, hackathons, business cases). | Must |
| FR-08 | The projects/skills section shall show technical skills and link to the author's public GitHub profile. | Must |
| FR-09 | The site shall present future study and career plans (data, blockchain, security). | Must |
| FR-10 | The contact section shall provide LinkedIn and GitHub links and a contact form with client-side and server-side validation and localized messages. | Must |
| FR-11 | Each language version shall include a short privacy statement explaining what data the form collects and how it is used. | Must |
| FR-12 | A custom 404 page shall offer links back to all three language versions. | Should |
| FR-13 | The navigation shall highlight the section currently in view and provide a "back to top" control. | Could |

## 3. Non-functional requirements

| ID | Category | Requirement | Measure |
|---|---|---|---|
| NFR-01 | Responsiveness | Layout works without horizontal scrolling from 320 px to 1920 px wide. | Manual check at 320, 375, 768, 1024, 1440, 1920 px |
| NFR-02 | Usability | Any section is reachable in ≤ 2 interactions from any page; navigation is sticky. | Manual test with an external user |
| NFR-03 | Accessibility | WCAG 2.1 AA: colour contrast ≥ 4.5:1, alt text, keyboard navigation, visible focus, skip link, `prefers-reduced-motion` respected. | Lighthouse Accessibility ≥ 90, WAVE 0 errors |
| NFR-04 | Privacy | No phone, home address, grades, ID numbers or documents are published; no third-party trackers or external fonts. | Content review against T2 table; DevTools Network shows no third-party requests |
| NFR-05 | Security | Site served only over HTTPS; form input validated server-side; no secrets committed to the repository; no inline JavaScript. | securityheaders / manual check; `git grep` for secrets |
| NFR-06 | Performance | Mobile page weight < 1 MB, images in WebP/SVG, no blocking third-party resources. | Lighthouse Performance ≥ 85 (mobile) |
| NFR-07 | Maintainability | No build step; shared CSS/JS files; consistent naming; repository instructions in AGENTS.md. | Code review checklist |
| NFR-08 | Internationalisation | UTF-8 everywhere; correct `lang` attribute per page; `hreflang` alternates; consistent terminology via glossary. | W3C validator; visual check of Kazakh letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і) on deployed site |
| NFR-09 | Compatibility | Works in current Chrome, Firefox, Edge, Safari and mobile Chrome/Safari. | Manual cross-browser test |

---

## 4. User stories and acceptance criteria

**US-01 — Choose a language** (FR-01, NFR-08)
As a Kazakh-speaking visitor, I want to choose my language on the first screen so that I can read the site comfortably.
- **AC-01** Given I open `/` for the first time, When the page loads, Then I see three clearly labelled buttons: «Қазақша», «Русский», «English».
- **AC-02** Given I selected «Қазақша» earlier, When I open `/` again, Then I am taken to `/kk/` automatically and can still return to the chooser.

**US-02 — Switch language without getting lost** (FR-02)
As a visitor reading the Education section, I want to switch language and stay in the same section so that I don't lose my place.
- **AC-03** Given I am at `/en/#education`, When I click «РУ» in the switcher, Then `/ru/#education` opens and the Education section is in view.
- **AC-04** Given any language page, When I look at the header (desktop) or open the menu (mobile), Then the language switcher is visible and indicates the current language.

**US-03 — Check education and subjects** (FR-04, FR-05)
As a teacher, I want to see the student's education and completed subjects so that I can verify their background.
- **AC-05** Given I open the Education section, When I read it, Then I see KBTU, the School of IT and Engineering, the major and the previous high school.
- **AC-06** Given I open the Subjects section, When I read it, Then I see at least 8 subjects, each with a description, in the selected language.

**US-04 — Evaluate skills and plans** (FR-07, FR-08, FR-09)
As a recruiter, I want to see skills, projects, activities and plans so that I can decide whether to contact the author.
- **AC-07** Given I open the Projects section, When I click the GitHub link, Then the GitHub profile opens in a new tab with `rel="noopener noreferrer"`.
- **AC-08** Given I scroll the page, When I reach Activities and Plans, Then I see student government, volunteering, hackathons/business cases and the data/blockchain/security focus.

**US-05 — Contact the author safely** (FR-10, FR-11, NFR-05)
As a hackathon organiser, I want to send a message through the site so that I can invite Aibyn without needing his phone number.
- **AC-09** Given I submit the form with an empty name or an invalid e-mail, When I press Send, Then a validation message appears in the current language next to the field and the form is not sent.
- **AC-10** Given I submit valid data, When the server accepts it, Then I see a localized success message; Given the server fails, Then I see a localized error message and alternative contact links.
- **AC-11** Given I am in the contact section, When I read it, Then I see a privacy statement explaining what is collected and why.

**US-06 — Use the site on a phone** (NFR-01, NFR-02)
As a mobile visitor, I want a readable layout and a compact menu so that I can browse comfortably on a small screen.
- **AC-12** Given a 375 px wide screen, When I open any language page, Then there is no horizontal scroll and the menu collapses into a burger button.
- **AC-13** Given the mobile menu is open, When I tap a section link, Then the menu closes and the page scrolls to that section.

**US-07 — Accessible browsing** (NFR-03)
As a keyboard or screen-reader user, I want to navigate without a mouse and without distracting motion.
- **AC-14** Given I press Tab on page load, When focus moves, Then a "Skip to content" link appears first and every interactive element shows a visible focus outline.
- **AC-15** Given my OS has "reduce motion" enabled, When I open the site, Then scroll and hero animations are disabled.

**US-08 — Recover from a wrong link** (FR-12)
As a visitor following a broken link, I want a helpful error page so that I can continue browsing.
- **AC-16** Given I open a non-existent URL, When the server responds, Then a custom 404 page appears with links to `/kk/`, `/ru/` and `/en/`.

---

## 5. Prioritised backlog

| # | Item | Linked IDs | Priority | Iteration |
|---|---|---|---|---|
| B-01 | Generate first version in Bolt.new from requirements + design | FR-01…FR-11 | Must | 1 |
| B-02 | Language chooser + localStorage preference | FR-01, AC-01, AC-02 | Must | 1 |
| B-03 | Language switcher preserving section anchor | FR-02, AC-03, AC-04 | Must | 1 |
| B-04 | Content sections (hero, education, subjects, projects, activities, interests, plans) | FR-03…FR-09 | Must | 1 |
| B-05 | Responsive layout + mobile menu | NFR-01, AC-12, AC-13 | Must | 1 |
| B-06 | Manual review and correction of KK/RU translations | NFR-08, R-1 | Must | 2 |
| B-07 | Contact form: client validation (JS) + server handler (PHP) + privacy statement | FR-10, FR-11, AC-09…AC-11 | Must | 2 |
| B-08 | Accessibility pass (skip link, focus, contrast, reduced motion) | NFR-03, AC-14, AC-15 | Must | 2 |
| B-09 | Agentic code review and fixes | T7 | Must | 2 |
| B-10 | 404 page, `.htaccess` (HTTPS redirect, headers) | FR-12, NFR-05 | Should | 2 |
| B-11 | Deploy to InfinityFree, test on public URL | T8 | Must | 2 |
| B-12 | Active-section highlighting, back-to-top button | FR-13 | Could | 2 |
| B-13 | Dark theme toggle | — | Won't (this release) | — |

## 6. Iterations and checkpoint log

| Iteration | Dates | Goal |
|---|---|---|
| Iteration 1 | 2026-12-03 → 12-04 | Requirements, design, Bolt.new first version, static trilingual site running locally |
| Iteration 2 | 2026-12-04 → 12-06 | Translation review, contact backend, accessibility, agentic review, deployment, testing, report |

### Changes after supervision checkpoints

No supervision meetings with the teacher were held during this project. Each checkpoint was therefore **self-reviewed** against the checkpoint criteria on the date shown, and the resulting changes are recorded below.

| Checkpoint | Date | Self-review observation | Change made | Affected IDs |
|---|---|---|---|---|
| CP-01 Requirements approval | 2026-12-03 | Brief requires ≥ 8 FR, ≥ 6 NFR, ≥ 6 user stories with acceptance criteria; draft had 13 / 9 / 8. Major and year were unknown; subject descriptions were written from typical syllabi | Author supplied "Information Systems, 3rd year"; author confirmed all eight subject descriptions | FR-04, FR-05, CI-02, CI-04 |
| CP-02 Design approval | 2026-12-03 | Design had sitemap, wireframes, architecture, 5 decisions and 4 UML sources; risk R-2 (Bolt may produce React/Vite) needed a design-level guard | Prompt fixed the stack to vanilla HTML/CSS/JS with an exact file structure; no-JS behaviour made explicit | D-1, D-2, R-2 |
| CP-03 Prototype review | 2026-12-03 | Bolt.new first output reviewed line by line and at six screen widths | Defects D-01…D-11 fixed (layout, Kazakh translation, leftovers, form handling, ES6); PHP backend and tests added | NFR-01, NFR-07, NFR-08, FR-10 |
| CP-04 Quality review | 2026-12-03 | Independent agentic review by Bolt.new: 14 findings | 9 accepted, 3 corrected or partly accepted, 2 rejected (`05_agentic_review.md`); Bolt's auto-commits reverted | NFR-03, NFR-05, NFR-06, AC-10 |
| CP-05 Launch review | 2026-12-05 | Deployed-site checks: form failed (D-12, D-14), `.DS_Store` uploaded (D-13), first test run hit CSP and host bot check, first Lighthouse run distorted by extensions | Config fixed and `contact.php` hardened; `.DS_Store` denied; test script fixed → 17/17; Lighthouse re-run in incognito → 97/100/100/100 | FR-10, NFR-03, NFR-05, NFR-06 |
