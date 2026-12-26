"""Optional browser acceptance for this public static showcase.
Run a local server (python3 -m http.server 8080 --directory docs),
install Playwright and its Chromium browser, then run this script.
"""
import os
from playwright.sync_api import sync_playwright, expect

base = os.environ.get("SHOWCASE_URL", "http://127.0.0.1:8080")
with sync_playwright() as pw:
    options = {}
    if os.getenv("PLAYWRIGHT_CHROMIUM_EXECUTABLE"):
        options["executable_path"] = os.environ["PLAYWRIGHT_CHROMIUM_EXECUTABLE"]
    browser = pw.chromium.launch(**options)
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(base)
    expect(page.get_by_role("heading", name="Your hiring pipeline")).to_be_visible()
    expect(page.get_by_role("heading", name="Lindi Maseko")).to_be_visible()
    page.get_by_role("button", name="Required", exact=True).click()
    expect(page.get_by_text("3 requirements in this view")).to_be_visible()
    page.get_by_text("View source evidence (3 requirements)").click()
    page.get_by_text("TypeScript required", exact=False).click()
    expect(page.get_by_text("Developed a TypeScript service for inventory records.", exact=False)).to_be_visible()
    page.get_by_label("Search name").fill("Alex")
    expect(page.get_by_role("heading", name="Alex Naidoo")).to_be_visible()
    page.get_by_role("button", name="Candidate", exact=True).click()
    page.get_by_label("Search jobs").fill("Backend")
    expect(page.get_by_role("heading", name="Junior data engineer")).to_have_count(0)
    expect(page.get_by_role("button", name="Apply with sample CV")).to_be_disabled()
    page.get_by_role("button", name="Save job").click()
    expect(page.get_by_role("button", name="Saved ✓")).to_be_visible()
    page.get_by_label("I agree to attach").check()
    page.get_by_role("button", name="Apply with sample CV").click()
    expect(page.get_by_role("button", name="Applied ✓")).to_be_disabled()
    page.get_by_role("button", name="Employer", exact=True).click()
    page.get_by_label("Search name").fill("Jamie")
    expect(page.get_by_role("heading", name="Jamie Example")).to_be_visible()
    page.get_by_label("Hiring stage").select_option("Screening")
    page.get_by_role("button", name="Update stage").click()
    page.get_by_role("button", name="Candidate", exact=True).click()
    expect(page.locator(".application-row").get_by_text("Screening")).to_be_visible()
    page.get_by_role("button", name="Administration", exact=True).click()
    page.get_by_label("Search organisations").fill("Mosaic")
    expect(page.get_by_role("cell", name="Cedar Labs")).to_have_count(0)
    page.get_by_role("button", name="Architecture & results").click()
    expect(page.get_by_role("heading", name="Private platform architecture")).to_be_visible()
    page.get_by_role("button", name="Switch to light mode").click()
    expect(page.locator("html")).to_have_attribute("data-theme", "light")
    page.get_by_role("button", name="Reset demo").click()
    expect(page.get_by_role("heading", name="Lindi Maseko")).to_be_visible()
    page.get_by_role("button", name="Switch to dark mode").click()
    if os.getenv("SHOWCASE_SCREENSHOT_DIR"):
        page.screenshot(path=os.path.join(os.environ["SHOWCASE_SCREENSHOT_DIR"], "showcase-desktop.png"), full_page=True)
    page.set_viewport_size({"width":390,"height":844})
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), "Mobile layout overflows"
    if os.getenv("SHOWCASE_SCREENSHOT_DIR"):
        page.screenshot(path=os.path.join(os.environ["SHOWCASE_SCREENSHOT_DIR"], "showcase-mobile.png"), full_page=True)
    assert not errors, errors
    browser.close()
print("Public showcase browser acceptance passed: evidence filters/details, applicant search, save/apply, cross-workspace stages, admin search, architecture, theme, reset, mobile layout.")
