# import pytest
# from config import logger
# from pages.login_page import LoginPage

# @pytest.mark.parametrize("browser_name", ["chromium"])  # expand to firefox, webkit if desired
# def test_cross_browser_login(browser_name, playwright_instance):
#     logger.info("Cross-browser test on %s", browser_name)
#     browser = getattr(playwright_instance, browser_name).launch(headless=True)
#     ctx = browser.new_context()
#     page = ctx.new_page()
#     login = LoginPage(page)
#     login.navigate()
#     # Use env creds from config when running; we import inside test to avoid circular import earlier
#     from config import TEST_USERNAME, TEST_TOKEN
#     login.login(TEST_USERNAME, TEST_TOKEN)
#     assert login.is_logged_in()
#     ctx.close()
#     browser.close()


# tests/test_cross_platform.py (MODIFIED)
# tests/test_cross_platform.py (CRITICAL MODIFICATION)
# tests/test_cross_platform.py (Simplified Assertion)

import pytest
from loguru import logger
from pages.login_page import LoginPage
# Ensure correct imports
from config import TEST_USERNAME, TEST_UI_PASSWORD 

@pytest.mark.parametrize("browser_name", ["chromium"]) # expand to firefox, webkit if desired
def test_cross_browser_login(browser_name, playwright_instance):
    logger.info("Cross-browser test on %s", browser_name)
    
    # Using headless=True is appropriate for cross-browser testing
    browser = getattr(playwright_instance, browser_name).launch(headless=True)
    ctx = browser.new_context()
    page = ctx.new_page()
    login = LoginPage(page)
    
    login.navigate()
    # CRITICAL: The waits are now handled inside login.login()
    login.login(TEST_USERNAME, TEST_UI_PASSWORD)

    # Simple assertion: relies on the robust waits inside login.login()
    assert login.is_logged_in(), f"Cross-browser login failed for {browser_name} - profile menu not visible."
    
    # Ensure browser is closed after a dedicated browser launch
    browser.close()