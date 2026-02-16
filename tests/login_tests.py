from utils.browser_setup import get_browser

URL = "https://practicetestautomation.com/practice-test-login/"


def execute_test(test_name, username, password, reporter):
    playwright, browser, page = get_browser()

    page.goto(URL)
    page.fill("#username", username)
    page.fill("#password", password)
    page.click("#submit")

    try:
        if page.url.endswith("logged-in-successfully/"):
            result = "PASS"
        elif page.locator("#error").is_visible():
            result = "PASS"
        else:
            result = "FAIL"
    except:
        result = "FAIL"

    # Save screenshot
    page.screenshot(path=f"screenshots/{test_name}.png")

    reporter.log(test_name, result)

    browser.close()
    playwright.stop()
