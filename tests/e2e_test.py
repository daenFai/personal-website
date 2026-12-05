"""
Automated browser checks for the personal website (T6).

Usage:
    pip install playwright && playwright install chromium
    php -S localhost:8000            # in the project root (or use the deployed URL)
    python tests/e2e_test.py http://localhost:8000
    python tests/e2e_test.py https://<your-subdomain>.freedev.app

Each check prints PASS/FAIL with the acceptance-criterion ID it verifies.
"""
import os
import sys
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000").rstrip("/")
CHROME = os.environ.get("CHROME_PATH")  # optional: path to a local Chrome binary
results = []


def check(test_id, ac, title, ok, detail=""):
    results.append((test_id, ac, title, ok, detail))
    print(f"{'PASS' if ok else 'FAIL'}  {test_id} [{ac}] {title} {('- ' + detail) if detail else ''}")


with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME) if CHROME else p.chromium.launch()
    # One shared context behaves like one real visitor. A fresh context per test would hit
    # InfinityFree's first-visit bot check (JS cookie + redirect) on every page, which drops
    # the #hash and is not what a real user experiences.
    ctx = browser.new_context()

    def new_page(width=1280, height=800):
        page = ctx.new_page()
        page.set_viewport_size({"width": width, "height": height})
        return page

    # TC-01 chooser shows three languages (AC-01)
    pg = new_page()
    pg.goto(f"{BASE}/")
    labels = pg.locator(".chooser__btn").all_inner_texts()
    check("TC-01", "AC-01", "Chooser shows Қазақша/Русский/English",
          labels == ["Қазақша", "Русский", "English"], str(labels))

    # TC-02 choice remembered and auto-redirect; ?choose=1 bypasses (AC-02)
    pg.click("text=Қазақша")
    pg.wait_for_url(f"{BASE}/kk/")
    pg.goto(f"{BASE}/")
    pg.wait_for_url(f"{BASE}/kk/")
    redirected = pg.url.endswith("/kk/")
    pg.goto(f"{BASE}/?choose=1")
    stays = pg.locator(".chooser").count() == 1
    check("TC-02", "AC-02", "Saved language redirects, ?choose=1 shows chooser", redirected and stays)
    pg.close()

    # TC-03 language switch keeps section (AC-03)
    pg = new_page(1280, 800)
    pg.goto(f"{BASE}/en/")
    pg.click(".site-nav__link[href='#education']")
    pg.wait_for_timeout(500)
    pg.click(".lang-switch__link[data-lang='ru']")
    pg.wait_for_load_state()
    check("TC-03", "AC-03", "/en/#education -> RU keeps #education", pg.url.endswith("/ru/#education"), pg.url)

    # TC-04 switcher visible and marks current language on every page (AC-04)
    ok = True
    for lang in ["kk", "ru", "en"]:
        pg.goto(f"{BASE}/{lang}/")
        cur = pg.locator(".lang-switch__link[aria-current='true']")
        ok &= cur.count() == 1 and cur.get_attribute("data-lang") == lang and cur.is_visible()
    check("TC-04", "AC-04", "Switcher visible, current language marked", ok)

    # TC-05 lang attribute, UTF-8, translated title on every page (NFR-08)
    ok, detail = True, []
    for lang in ["kk", "ru", "en"]:
        pg.goto(f"{BASE}/{lang}/")
        html_lang = pg.get_attribute("html", "lang")
        charset = pg.locator("meta[charset]").get_attribute("charset").lower()
        title = pg.title()
        ok &= html_lang == lang and charset == "utf-8" and bool(title)
        detail.append(f"{lang}:{title}")
    pg.goto(f"{BASE}/kk/")
    body = pg.inner_text("body")
    kk_letters = all(ch in body for ch in "әғқңөұүі")
    check("TC-05", "NFR-08", "lang/charset/title correct; Kazakh letters render", ok and kk_letters, "; ".join(detail))

    # TC-06 education + 8 subjects in every language (AC-05, AC-06)
    ok = True
    for lang in ["kk", "ru", "en"]:
        pg.goto(f"{BASE}/{lang}/")
        ok &= pg.locator("#education .timeline__item").count() == 2
        ok &= pg.locator("#subjects .card").count() >= 8
    check("TC-06", "AC-05/AC-06", "Education (2 items) and >=8 subjects in all languages", ok)

    # TC-07 external links safe (AC-07)
    pg.goto(f"{BASE}/en/")
    ext = pg.locator("a[target='_blank']")
    ok = ext.count() > 0 and all("noopener" in (ext.nth(i).get_attribute("rel") or "") for i in range(ext.count()))
    check("TC-07", "AC-07", "All target=_blank links have rel=noopener", ok, f"{ext.count()} links")

    # TC-08 empty form -> localized errors, nothing sent (AC-09)
    requests = []
    pg.on("request", lambda r: requests.append(r.url) if "contact.php" in r.url else None)
    pg.goto(f"{BASE}/kk/#contact")
    pg.click(".js-contact-form button[type=submit]")
    err = pg.inner_text("#name-error")
    check("TC-08", "AC-09", "Empty submit shows Kazakh error, no request", err == "Атыңызды жазыңыз." and not requests, err)

    # TC-09 invalid e-mail -> error (AC-09)
    pg.goto(f"{BASE}/ru/#contact")
    pg.fill("#contact-name", "Тест")
    pg.fill("#contact-email", "not-an-email")
    pg.fill("#contact-message", "Проверка формы обратной связи")
    pg.click(".js-contact-form button[type=submit]")
    check("TC-09", "AC-09", "Invalid e-mail shows Russian error", pg.inner_text("#email-error") == "Некорректный e-mail адрес.")

    # TC-10 valid submit -> server answer shown as localized status (AC-10)
    # NOTE: on the live site this stores one real test message (counts toward the 3 / 10 min limit)
    pg.goto(f"{BASE}/en/#contact")
    pg.fill("#contact-name", "Automated test")
    pg.fill("#contact-email", "test@example.com")
    pg.fill("#contact-message", "Automated end-to-end test message.")
    pg.click(".js-contact-form button[type=submit]")
    # wait_for_function("...") would need eval(), which our CSP (script-src 'self') blocks
    pg.locator(".form__status.is-success, .form__status.is-error").wait_for(timeout=20000)
    status = pg.inner_text(".form__status")
    check("TC-10", "AC-10", "Valid submit shows localized success or graceful error", bool(status), status)

    # TC-11 privacy statement present (AC-11)
    ok = True
    for lang in ["kk", "ru", "en"]:
        pg.goto(f"{BASE}/{lang}/")
        ok &= pg.locator("#contact .privacy p").inner_text().strip() != ""
    check("TC-11", "AC-11", "Privacy statement in all languages", ok)
    pg.close()

    # TC-12 mobile: no horizontal scroll, burger works (AC-12, AC-13)
    pg = new_page(375, 740)
    ok = True
    for w in [320, 375]:
        pg.set_viewport_size({"width": w, "height": 740})
        for lang in ["kk", "ru", "en"]:
            pg.goto(f"{BASE}/{lang}/")
            ok &= pg.evaluate("document.documentElement.scrollWidth") <= w
    check("TC-12", "AC-12/NFR-01", "No horizontal scroll at 320/375 px", ok)

    pg.goto(f"{BASE}/en/")
    pg.click(".burger")
    opened = pg.locator("#site-nav").is_visible() and pg.get_attribute(".burger", "aria-expanded") == "true"
    pg.click("#site-nav a[href='#plans']")
    pg.wait_for_timeout(500)
    closed = pg.get_attribute(".burger", "aria-expanded") == "false"
    check("TC-13", "AC-13", "Burger opens, link closes menu", opened and closed)
    pg.close()

    # TC-14 skip link first focusable + focus visible (AC-14)
    pg = new_page(1280, 800)
    pg.goto(f"{BASE}/en/")
    pg.keyboard.press("Tab")
    focused = pg.evaluate("document.activeElement.className")
    outline = pg.evaluate("getComputedStyle(document.activeElement).outlineStyle")
    check("TC-14", "AC-14", "First Tab focuses skip link with visible outline",
          "skip-link" in focused and outline != "none", f"{focused} / {outline}")
    pg.close()

    # TC-15 reduced motion disables animations (AC-15)
    rm_ctx = browser.new_context(reduced_motion="reduce")
    pg = rm_ctx.new_page()
    pg.goto(f"{BASE}/en/")
    anim = pg.evaluate("getComputedStyle(document.querySelector('.hero')).animationName")
    reveal_opacity = pg.evaluate("getComputedStyle(document.querySelector('.reveal')).opacity")
    check("TC-15", "AC-15", "Reduced motion: hero animation none, reveal visible",
          anim == "none" and reveal_opacity == "1", f"{anim}, opacity {reveal_opacity}")
    rm_ctx.close()

    # TC-16 unknown URL -> custom 404 (AC-16) — needs Apache (.htaccess), i.e. deployed site
    pg = new_page()
    resp = pg.goto(f"{BASE}/this-page-does-not-exist")
    has_links = pg.locator("a[href='/kk/']").count() and pg.locator("a[href='/en/']").count()
    check("TC-16", "AC-16", "404 status with custom trilingual page",
          resp.status == 404 and bool(has_links), f"status {resp.status}")
    pg.close()

    # TC-17 no third-party requests (NFR-04)
    pg = new_page()
    hosts = set()
    pg.on("request", lambda r: hosts.add(r.url.split("/")[2]))
    pg.goto(f"{BASE}/en/")
    pg.wait_for_load_state("networkidle")
    own = BASE.split("/")[2]
    check("TC-17", "NFR-04", "No third-party requests", hosts <= {own}, str(hosts))
    pg.close()

    browser.close()

passed = sum(1 for r in results if r[3])
print(f"\n{passed}/{len(results)} checks passed")
sys.exit(0 if passed == len(results) else 1)
