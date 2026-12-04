"""Isolated local Playwright smoke test; requires package and Chromium installation."""

from playwright.sync_api import sync_playwright


def main() -> None:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        try:
            page = browser.new_page()
            page.set_content("<title>MANORAX</title><h1>Environment verification</h1>")
            assert page.title() == "MANORAX"
            assert page.locator("h1").inner_text() == "Environment verification"
        finally:
            browser.close()
    print("PLAYWRIGHT_OK")


if __name__ == "__main__":
    main()
