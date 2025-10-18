from playwright.sync_api import sync_playwright
from config import TEST_USERNAME, TEST_UI_PASSWORD

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://github.com/login")
    page.fill("input[name='login']", TEST_USERNAME)
    page.fill("input[name='password']", TEST_UI_PASSWORD)
    page.click("input[name='commit']")
    page.wait_for_selector("summary[aria-label*='View profile']")
    context.storage_state(path="state.json")  # saves cookies + localStorage
    browser.close()
