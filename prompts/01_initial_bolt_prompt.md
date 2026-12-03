# Initial prompt for Bolt.new (Iteration 1)

> Copy everything between the lines into Bolt.new as ONE message.
> Save: (1) this exact prompt, (2) a screenshot of Bolt's first answer, (3) the first generated files (Download/Export ZIP) — the assignment requires the "exact initial prompt and first usable output".

---

You are building my personal website for a university Software Engineering assignment. Follow the requirements exactly. Do not invent any facts about me — use only the content given below.

## Tech constraints (mandatory)
- Plain **HTML5 + CSS3 + vanilla JavaScript (ES6)**. NO React, NO Vue, NO Tailwind build, NO npm dependencies, NO build step. The files must run by simply opening them / uploading to shared hosting (InfinityFree, Apache, no Node.js).
- If your environment needs a dev server for preview, use a minimal static server only; the final files must not depend on it.
- No external CDNs, no Google Fonts, no analytics. Use a system font stack: `system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif`.
- No inline `<script>` blocks and no inline event handlers (`onclick=`) — all JS in `assets/js/main.js` (loaded with `defer`).
- UTF-8 everywhere (`<meta charset="utf-8">`). The Kazakh letters ә ғ қ ң ө ұ ү һ і must display correctly.

## File structure (create exactly this)
```
index.html              -> language chooser page
en/index.html           -> English one-page profile
ru/index.html           -> Russian one-page profile
kk/index.html           -> Kazakh one-page profile
404.html                -> trilingual error page with links to /kk/ /ru/ /en/
assets/css/style.css    -> one shared stylesheet
assets/js/main.js       -> one shared script
assets/img/favicon.svg  -> simple "A" monogram favicon
README.md               -> how to run and deploy
```

## Requirements
- **FR-01 Language chooser** (`/index.html`): three large buttons «Қазақша», «Русский», «English» on an animated blue gradient background, with my name. Clicking saves the choice to `localStorage` key `lang` and opens `/kk/`, `/ru/` or `/en/`. If `localStorage.lang` exists, redirect automatically — unless the URL contains `?choose=1`.
- **FR-02 Language switcher** in the header of every language page: `ҚАЗ | РУС | ENG`, current language visually marked and `aria-current="true"`. When clicked, JS must keep the current `location.hash` (e.g. `/en/#education` → `/ru/#education`) and update `localStorage`. Links must also work without JS (plain hrefs). Also include a small "change language" link to `/?choose=1` in the footer.
- **Same section IDs in all three languages:** `home`, `education`, `subjects`, `projects`, `activities`, `interests`, `plans`, `contact`.
- Each language page: correct `<html lang="kk|ru|en">`, translated `<title>` and `<meta name="description">`, and `<link rel="alternate" hreflang="...">` for all three languages.
- **Sticky header** with my "A" monogram + name, anchor navigation to all sections, language switcher. On screens ≤ 767px the nav collapses into a burger button (`aria-expanded`, `aria-controls`); menu closes on link click and on `Esc`.
- **Active section highlighting** in the nav using IntersectionObserver; **back-to-top** button.
- **Contact form** (name, e-mail, message, plus a hidden honeypot field named `website`): client-side validation in JS with messages in the page language (required fields, valid e-mail, message 10–2000 chars). Show errors next to fields with `aria-describedby` and `aria-live`. For now, on valid submit, `fetch` POST to `/contact.php`; if the request fails, show a localized error message suggesting LinkedIn instead. (I will write contact.php myself later — do not create a backend.)
- **Privacy statement** under the contact form (text given below).
- External links: `target="_blank" rel="noopener noreferrer"`.

## Design
- Bright, modern, professional. Colours: primary blue `#1E5EFF`, deep navy `#0B1B3F`, white `#FFFFFF`, light grey `#F3F5F9`, grey text `#4B5563`, accent cyan `#38BDF8`. Use CSS custom properties for all colours/spacing.
- Hero: animated blue gradient (slowly moving), large greeting, role line with a typing or gradient-underline animation, two buttons ("View projects", "Contact me"), and an SVG "A" monogram in a glowing circle instead of a photo.
- Sections alternate white / light grey backgrounds. Cards with soft shadows and hover lift. Education as a vertical timeline. Subjects as a responsive grid of cards (4 cols desktop, 2 tablet, 1 mobile). Interests as icon chips (inline SVG icons). Plans as three highlighted cards.
- Scroll-reveal fade-up animation via IntersectionObserver.
- **All animations disabled under `@media (prefers-reduced-motion: reduce)`.**
- Mobile-first, responsive from 320px to 1920px, no horizontal scroll.

## Accessibility (WCAG 2.1 AA)
Semantic landmarks (`header`, `nav`, `main`, `section` with headings, `footer`), one `h1` per page, "Skip to content" link as first focusable element, visible `:focus-visible` outlines, colour contrast ≥ 4.5:1, `aria-label` on icon-only links, `alt` on images, form `<label>`s.

## Content (English master — translate faithfully into Russian and Kazakh)
Write natural, correct Russian and **literary Kazakh (Cyrillic)**. Keep the same structure and meaning in all three languages. Do not add achievements, numbers, awards or employers that are not listed here.

- **Name:** Aibyn
- **Role line:** IT & Engineering student at KBTU · Data · Blockchain · Security
- **Intro:** I'm a student at Kazakh-British Technical University. I enjoy understanding how systems work — from networks and databases to algorithms — and I want to build reliable and secure technology.
- **Education:**
  - Kazakh-British Technical University (KBTU), Almaty — School of Information Technology and Engineering. Major: Information Systems. 3rd-year student.
  - Previous school: Secondary school of Ybyrai Altynsarin village, Tselinograd district, Akmola region.
    (RU: Общеобразовательная школа села Ыбырая Алтынсарина, Целиноградский район, Акмолинская область. KK: Ыбырай Алтынсарин ауылының жалпы білім беретін мектебі, Целиноград ауданы, Ақмола облысы.)
- **Completed subjects (8 cards):**
  1. Computer Networks — how data travels across networks: the OSI and TCP/IP models, IP addressing, routing and core protocols.
  2. Statistics — collecting, describing and interpreting data; probability, distributions and hypothesis testing.
  3. Blockchain Technology and Applications — distributed ledgers, consensus mechanisms, cryptographic hashing and smart contracts.
  4. Databases — relational modelling, SQL, normalization and transactions.
  5. Calculus — limits, derivatives and integrals, and their use in modelling change.
  6. Algorithms and Data Structures — sorting, searching, graphs, trees and analysing complexity.
  7. Programming Principles — core programming concepts: variables, control flow, functions and problem decomposition.
  8. Web Development — building websites with HTML, CSS and JavaScript and how the web works.
- **Projects & skills:** Mostly university projects, published on GitHub. Skills chips: Python, SQL, HTML, CSS, JavaScript, Git, Networking basics, Blockchain fundamentals. Button: "See my projects on GitHub" → https://github.com/daenFai
- **Activities & achievements (4 cards):**
  - Student Government — member of my school's (faculty's) student government at KBTU.
  - Volunteering — taking part in volunteer initiatives.
  - Hackathons — participating in hackathons and building prototypes in a team under time pressure.
  - Business case competitions — solving business cases in teams and presenting solutions.
- **Interests (chips with icons):** Computer games, History, Strategy, Fiction literature, Fencing, Music, Languages.
- **Future plans (3 cards):** Data — working with data analysis and data engineering. Blockchain — building decentralized applications. Security — protecting systems and information. Short sentence: "I plan to grow as an engineer at the intersection of data, blockchain and security."
- **Contact:** LinkedIn → https://www.linkedin.com/in/aibynkabdygali · GitHub → https://github.com/daenFai · contact form.
- **Privacy statement:** This site does not use cookies, analytics or trackers. Your language choice is saved only in your own browser. If you use the contact form, your name, e-mail and message are stored on the hosting server only so that I can reply; they are not shared and are deleted after use. To have your message deleted, write to me on LinkedIn.
- **Footer:** © 2026 Aibyn · "Built with HTML, CSS and JavaScript" · change language link.

## Acceptance checks you must satisfy
- `/en/#education` → click РУС → `/ru/#education` opens at Education.
- At 375px width: no horizontal scroll, burger menu works, cards in one column.
- Submitting the form empty shows localized errors and does not send.
- With reduced motion enabled, nothing animates.
- No placeholder text (no "Lorem ipsum"), no invented facts, no unused files.

When finished, list the files you created and briefly explain how the language switching works.

---
