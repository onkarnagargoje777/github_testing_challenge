# import os
# import pytest
# from playwright.sync_api import sync_playwright, TimeoutError as PWTimeoutError
# from config import BROWSER, HEADLESS, logger
# from datetime import datetime

# @pytest.fixture(scope="session")
# def playwright_instance():
#     with sync_playwright() as p:
#         yield p

# @pytest.fixture(scope="session")
# def browser_context(playwright_instance):
#     logger.info("Starting browser context: %s headless=%s", BROWSER, HEADLESS)
#     browser = getattr(playwright_instance, BROWSER).launch(headless=HEADLESS)
#     context = browser.new_context()
#     yield context
#     context.close()
#     browser.close()

# @pytest.fixture
# def page(browser_context):
#     page = browser_context.new_page()
#     yield page
#     try:
#         if pytest.last_failed:  # pytest attribute set by plugin/hook below
#             timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
#             screenshot_path = f"reports/screenshots/failure-{timestamp}.png"
#             os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
#             page.screenshot(path=screenshot_path, full_page=True)
#             logger.error("Saved failure screenshot: %s", screenshot_path)
#     except Exception:
#         # best-effort only
#         pass
#     page.close()

# def pytest_exception_interact(node, call, report):
#     # mark that a failure happened, so page fixture can save screenshot (simple approach)
#     pytest.last_failed = True


import pytest
from playwright.sync_api import sync_playwright
from config import BROWSER, HEADLESS, logger

@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope="session")
def browser_context(playwright_instance):
    """
    Launch browser with saved session.
    """
    browser = getattr(playwright_instance, BROWSER).launch(headless=HEADLESS)
    
    try:
        # Load saved session if exists
        context = browser.new_context(storage_state="state.json")
        logger.info("Loaded saved session from state.json")
    except Exception:
        context = browser.new_context()
        logger.warning("No saved session found. Tests will attempt login manually.")

    yield context

    # Save session for future runs
    context.storage_state(path="state.json")
    browser.close()

@pytest.fixture
def page(browser_context):
    """
    Provide a new page for each test using the browser context.
    """
    page = browser_context.new_page()
    yield page
    page.close()
