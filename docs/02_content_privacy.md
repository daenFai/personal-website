# T2. Content, Privacy and Ethical Review

## 1. Content inventory (all three languages)

Every text block exists in KK, RU and EN with identical structure and the same section IDs.

| Content ID | Section (anchor) | Item | EN | RU | KK | Source / owner |
|---|---|---|---|---|---|---|
| CI-01 | `#home` | Name, role line, intro paragraph | ✔ | ✔ | ✔ | Written by the author |
| CI-02 | `#education` | KBTU, School of IT and Engineering, major (Information Systems), 3rd year | ✔ | ✔ | ✔ | Author (facts verifiable on KBTU site) |
| CI-03 | `#education` | Previous high school (official name shortened) | ✔ | ✔ | ✔ | Author |
| CI-04 | `#subjects` | 8 subject cards with one-line descriptions | ✔ | ✔ | ✔ | Author; descriptions checked against course syllabi |
| CI-05 | `#projects` | Skills list + link to GitHub profile | ✔ | ✔ | ✔ | Author; GitHub `daenFai` |
| CI-06 | `#activities` | Student government, volunteering, hackathons, business cases | ✔ | ✔ | ✔ | Author |
| CI-07 | `#interests` | Games, history, strategy, fiction, fencing, music, languages | ✔ | ✔ | ✔ | Author |
| CI-08 | `#plans` | Data, blockchain, security | ✔ | ✔ | ✔ | Author |
| CI-09 | `#contact` | LinkedIn, GitHub, contact form labels, validation messages, privacy statement | ✔ | ✔ | ✔ | Author |
| CI-10 | all | Navigation labels, buttons, page `<title>`, meta description | ✔ | ✔ | ✔ | Author |
| CI-11 | `404.html` | Error message in three languages | ✔ | ✔ | ✔ | Author |

### External items (media, icons, code)

| Item | Where used | Source | Owner / licence |
|---|---|---|---|
| Profile photo *(optional)* | Hero | Taken by/of the author with consent | Author — all rights reserved. If no photo is used, an SVG monogram «A» is shown instead. |
| GitHub and LinkedIn icons | Contact, footer | Simple Icons (simpleicons.org) | CC0 1.0; logos are trademarks of GitHub Inc. and LinkedIn Corp., used only to identify links |
| UI icons (inline SVG) | Sections | Hand-written / Lucide (lucide.dev) | ISC licence (if Lucide is used) |
| Fonts | All | System font stack (no download) | Provided by the visitor's OS |
| Code | All | Generated with Bolt.new, then edited by the author | Author; repository licence MIT (code) — personal text and photos are not covered by MIT |

> No certificates or third-party photos are published. No other person is named or shown, so no third-party permission is needed. If a team photo from a hackathon is added later, written permission from every person in it is required first.

## 2. Personal-data classification

| Detail | Class | Reason |
|---|---|---|
| First name «Aibyn» | Public | Needed to identify the site owner |
| Surname | Omitted on page text (appears only in LinkedIn URL) | Minimise data; author's choice |
| University, school, major | Public | Required by the brief |
| High school name and district | Public | Required by the brief; no street address |
| Subjects studied | Public | Required by the brief |
| Grades / GPA / transcripts | Omitted | Explicitly forbidden by the brief |
| Student ID, IIN, passport data | Omitted | Private identifiers |
| Phone number, home address | Omitted | Forbidden by the brief |
| Personal e-mail | Private (not shown) | Form messages arrive via server; address not exposed to scrapers |
| LinkedIn, GitHub profiles | Public | Professional, already public |
| Date of birth, exact age | Omitted | Not necessary |
| Photos | Public only if author chooses a professional portrait | — |
| Contact-form submissions (name, e-mail, message) | Private | Stored in a database not accessible from the public site; see privacy statement |

## 3. Contact method
- Public: LinkedIn and GitHub links.
- Contact form: the visitor's message is stored server-side (InfinityFree MySQL). The author's e-mail and phone are never shown, so the site does not expose unnecessary personal data.

## 4. Privacy and ethical risk assessment

| Risk | Description | Mitigation |
|---|---|---|
| **Oversharing** | A personal site can leak location, schedule or identifiers that enable stalking or identity theft. | Classification table above; only district/region of school, no address, no birth date, no phone; review before every release. |
| **Copyright** | Generated code or images may copy protected work; icons and logos have licences. | Only own photos; icons from CC0/ISC sources with licences listed; no stock images; AI output reviewed. |
| **False claims** | AI assistants tend to invent awards, numbers or titles ("won 1st place…"). | Every claim checked against the content inventory; hackathons/business cases described without invented results; review step recorded in AI evidence. |
| **Bias in generated text** | AI may produce exaggerated, generic or culturally inaccurate text, and lower-quality Kazakh than English. | Author rewrites the intro in his own words; Kazakh and Russian reviewed by the author as a native speaker; neutral tone. |
| **Account security** | Compromise of GitHub, InfinityFree or e-mail accounts could deface the site or leak data. | Unique strong passwords, 2FA on GitHub and e-mail, DB credentials kept in `config.php` excluded from Git, no passwords in submission files. |
| **Form data** | Visitors' messages are personal data. | Privacy statement, minimal fields, no tracking, messages deleted after the course or on request. |

## 5. Privacy statement (text used on the site, EN master)
> This site does not use cookies, analytics or trackers. Your language choice is saved only in your own browser (localStorage). If you use the contact form, your name, e-mail and message are stored on the hosting server only so that I can reply to you; they are not shared with anyone and are deleted after use. To have your message deleted, write to me via LinkedIn.
