# MT-12. User test with another person

**Site:** https://aibyn.infinityfree.io
**Duration:** ~15 minutes · **Device:** tester's own phone (preferred) or laptop
**Facilitator:** Aibyn · **Tester:** first name only + relation (e.g. "Dana, classmate") — no other personal data

## Rules for the facilitator
- Say: "We are testing the website, not you. Think aloud. I will not help unless you are completely stuck."
- Do not point at the screen or hint. Write down what the tester does and says.
- A task is **failed** if the tester gives up or needs a hint.

## Tasks

| # | Task (read aloud to the tester) | Success criterion | Linked |
|---|---|---|---|
| 1 | "Open the site and choose the language you are most comfortable with." | Opens chooser, picks a language | AC-01 |
| 2 | "Find out which university Aibyn studies at and what his major is." | Says "KBTU, Information Systems" | AC-05 |
| 3 | "Now switch the site to another language without losing the place you are reading." | Uses switcher; stays in Education | AC-03, AC-04 |
| 4 | "Find what Aibyn wants to do in the future and one of his hobbies." | Names data/blockchain/security + a hobby | AC-08 |
| 5 | "Send Aibyn a short message through the site. First try pressing Send with an empty form." | Sees error message, then sends successfully | AC-09, AC-10 |

## Questions after the tasks
1. What was easy? What was confusing?
2. Did anything look broken, slow or strange on your screen?
3. Was the text in Kazakh / Russian natural? Any mistakes?
4. On a scale of 1–5, how easy was it to find information?

## Result of the test that was actually run (2026-12-05)

| Item | Value |
|---|---|
| Tester | Author's sister (first-time visitor, did not take part in the project) |
| Format | **Remote, unmoderated**: the link was sent to her; she used the site on her own and reported back in a message |
| Device | Her own mobile phone |
| Reported outcome | "Everything works fine" — the site opened, she could use it on the phone; no problems or defects reported |
| Per-task observation | Not recorded — the tasks above were not read aloud and the session was not observed |

**Honest assessment.** The test confirms that a first-time visitor on a real phone, outside the developer's environment, could open and use the deployed site without help and found nothing broken (supports NFR-01, NFR-02, AC-12). Because it was unmoderated, it gives no task-level data (time, hesitation, wrong clicks), so it is weaker evidence than a moderated session. **Changes made after the test:** none were needed — no defects were reported. **Improvement for next time:** run the five tasks in a moderated 10–15 minute session and record each task, as planned in this script.
