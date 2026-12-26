"""Exercise the offline calculator on desktop and mobile layouts using the preview extra."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def check_page(browser, width, lang):
    page = browser.new_page(viewport={"width": width, "height": 840})
    page.set_default_timeout(5000)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("https://**/*", lambda route: route.abort())
    page.route("http://**/*", lambda route: route.abort())
    index = Path(__file__).resolve().parents[1] / "docs" / "index.html"
    page.goto(index.as_uri() + "?lang=" + lang)

    def check_exposure(total, unknown):
        for selector in ("#total", "#stock", "#sum"):
            expect(page.locator(selector)).to_have_text(total)
        expect(page.locator("#unknown")).to_have_text(unknown)
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")

    language = page.locator("#language")
    expect(language).to_have_text("English" if lang == "zh" else "中文")
    check_exposure("31.15%", "28.10%")
    page.locator('[data-weight="0"]').click()
    check_exposure("25.75%", "24.50%")
    page.locator('[data-weight="40"]').click()
    check_exposure("40.15%", "34.10%")
    page.get_by_role("slider").press("ArrowLeft")
    check_exposure("39.79%", "33.86%")
    language.click()
    expect(language).to_have_text("中文" if lang == "zh" else "English")
    check_exposure("39.79%", "33.86%")
    page.locator("#reset").click()
    expect(page.locator("#weight")).to_have_value("15")
    page.locator("summary").click()
    expect(page.locator("#formula")).to_be_visible()
    expect(page.locator("#formula")).to_contain_text("28.10%")
    check_exposure("31.15%", "28.10%")
    assert not errors, errors
    page.close()
    print(f"Passed at {width}px, starting in {lang}")


if __name__ == "__main__":
    with sync_playwright() as tools:
        chrome = tools.chromium.launch(channel="chrome")
        for viewport in (360, 1280):
            for language in ("en", "zh"):
                check_page(chrome, viewport, language)
        chrome.close()
