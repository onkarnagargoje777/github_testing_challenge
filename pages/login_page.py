# from config import GITHUB_WEB_URL, logger
# from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

# class LoginPage:
#     def __init__(self, page):
#         self.page = page
#         self.username_input = "input[name='login']"
#         self.password_input = "input[name='password']"
#         self.signin_button = "input[name='commit']"
#         self.profile_menu = "summary[aria-label*='View profile']"  # more flexible

#     def navigate(self):
#         logger.info("Navigate to login page")
#         self.page.goto(f"{GITHUB_WEB_URL}/login")
#         # wait until the username input is visible
#         self.page.wait_for_selector(self.username_input, timeout=10000)

#     def login(self, username, token):
#         logger.info("Filling login form for %s", username)
#         self.page.fill(self.username_input, username)
#         self.page.fill(self.password_input, token)
#         self.page.click(self.signin_button)

#         # wait until the profile menu is visible or timeout
#         try:
#             self.page.wait_for_selector(self.profile_menu, timeout=10000)
#         except PlaywrightTimeoutError:
#             logger.error("Profile menu did not appear after login")

#     def is_logged_in(self):
       
#         try:
#             return self.page.is_visible(self.profile_menu)
#         except Exception:
#             return False





# from config import GITHUB_WEB_URL, TEST_USERNAME, TEST_UI_PASSWORD, logger
# from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

# class LoginPage:
#     def __init__(self, page):
#         self.page = page
#         self.username_input = "input[name='login']"
#         self.password_input = "input[name='password']"
#         self.signin_button = "input[name='commit']"
#         self.profile_menu = "summary[aria-label*='View profile']"

#     def navigate(self):
#         """Navigate to GitHub login page"""
#         logger.info("Navigate to login page")
#         self.page.goto(f"{GITHUB_WEB_URL}/login")
#         self.page.wait_for_selector(self.username_input, timeout=10000)

#     def login(self, username=None, password=None):
#         """
#         Use saved session if available. Otherwise, fallback to username/password.
#         """
#         if self.is_logged_in():
#             logger.info("Already logged in, skipping login")
#             return

#         username = username or TEST_USERNAME
#         password = password or TEST_UI_PASSWORD

#         logger.info("Filling login form for %s", username)
#         self.page.fill(self.username_input, username)
#         self.page.fill(self.password_input, password)
#         self.page.click(self.signin_button)

#         try:
#             self.page.wait_for_selector(self.profile_menu, timeout=15000)
#             logger.info("Login successful")
#         except PlaywrightTimeoutError:
#             logger.error("Login failed or profile menu did not appear")

#     def is_logged_in(self):
#         """Check if profile menu is visible after login"""
#         try:
#             return self.page.is_visible(self.profile_menu)
#         except:
#             return False



# pages/login_page.py
# pages/login_page.py (Updated with Robust Waits)

from config import GITHUB_WEB_URL, TEST_USERNAME, TEST_UI_PASSWORD, logger
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.GITHUB_WEB_URL = GITHUB_WEB_URL 
        self.username_input = "input[name='login']"
        self.password_input = "input[name='password']"
        self.signin_button = "input[name='commit']"
        # Selector for the profile menu, confirming successful login
        self.profile_menu = "summary[aria-label*='View profile']" 

    def navigate(self):
        """Navigate to GitHub login page, or wait for login fields if needed."""
        logger.info("Navigate to login page")
        self.page.goto(f"{GITHUB_WEB_URL}/login")
        
        if not self.is_logged_in():
            try:
                self.page.wait_for_selector(self.username_input, timeout=10000)
            except PlaywrightTimeoutError:
                 logger.warning("Did not find login input. May be already logged in or on an error page.")

    def login(self, username=None, password=None):
        """Performs manual UI login using the actual GitHub password."""
        
        # Check if already logged in before starting login process
        if self.is_logged_in():
            logger.info("Already logged in, skipping manual login")
            return

        username = username or TEST_USERNAME
        password = password or TEST_UI_PASSWORD

        logger.info("Filling login form for %s", username)
        self.page.fill(self.username_input, username)
        self.page.fill(self.password_input, password)
        self.page.click(self.signin_button)
        
        # VITAL FIX: Force the test to wait for the dashboard to load completely

        try:
            # 1. Wait for URL to change (e.g., redirect to dashboard)
            # Use '**/', which matches any path starting with GITHUB_WEB_URL, e.g., 'https://github.com/'
            self.page.wait_for_url(f"{GITHUB_WEB_URL}/**", timeout=20000)
            
            # 2. Wait for the success indicator (profile menu)
            self.page.wait_for_selector(self.profile_menu, timeout=10000)
            logger.info("Login successful: Profile menu visible")
            
        except PlaywrightTimeoutError:
            # Check for 2FA or Error Messages here (as in previous steps)
            error_msg_selector = ".flash-error" 
            if self.page.is_visible(error_msg_selector, timeout=2000):
                error_text = self.page.text_content(error_msg_selector)
                logger.error("Login failed: GitHub returned error message: %s", error_text.strip())
            else:
                logger.error("Login failed: Profile menu did not appear or unexpected page loaded")


    def is_logged_in(self):
        """Check if profile menu is visible after login"""
        # We can keep this simple check, as the heavy lifting is now in login()
        return self.page.is_visible(self.profile_menu, timeout=1000)