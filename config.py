# import os
# from dotenv import load_dotenv
# from loguru import logger

# # Load .env file
# load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

# # GitHub API and Web URLs
# GITHUB_API_URL = "https://api.github.com"
# GITHUB_WEB_URL = "https://github.com"   # 👈 Added for UI tests

# # Credentials from .env
# TEST_USERNAME = os.getenv("GITHUB_USERNAME")
# TEST_TOKEN = os.getenv("GITHUB_TOKEN")


# # Default repo name
# DEFAULT_REPO_NAME = os.getenv("DEFAULT_REPO_NAME", "qa-automation-sample-repo")

# # Playwright browser config
# BROWSER = os.getenv("BROWSER", "chromium")
# HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

# # Logger setup
# logger.add("logs/tests.log", rotation="5 MB", level="INFO")









# import os
# from dotenv import load_dotenv
# from loguru import logger

# load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

# GITHUB_API_URL = "https://api.github.com"
# GITHUB_WEB_URL = "https://github.com"

# # API credentials (for API tests)
# TEST_USERNAME = os.getenv("GITHUB_USERNAME")
# TEST_TOKEN = os.getenv("GITHUB_TOKEN")   # Must be PAT for API

# # UI credentials (for Playwright tests)
# TEST_UI_PASSWORD = os.getenv("GITHUB_UI_PASSWORD")  # GitHub password for test account

# DEFAULT_REPO_NAME = os.getenv("DEFAULT_REPO_NAME", "qa-automation-sample-repo")
# BROWSER = os.getenv("BROWSER", "chromium")
# HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

# logger.add("logs/tests.log", rotation="5 MB", level="INFO")

import os
from dotenv import load_dotenv
from loguru import logger

# Load environment variables from .env file
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

GITHUB_API_URL = "https://api.github.com"
GITHUB_WEB_URL = "https://github.com"

# API credentials (for API tests)
TEST_USERNAME = os.getenv("GITHUB_USERNAME")
TEST_TOKEN = os.getenv("GITHUB_TOKEN") # Must be PAT for API

# UI credentials (for Playwright tests)
TEST_UI_PASSWORD = os.getenv("GITHUB_UI_PASSWORD") # GitHub password for test account

DEFAULT_REPO_NAME = os.getenv("DEFAULT_REPO_NAME", "qa-automation-sample-repo")

# CRITICAL LINES THAT MUST BE PRESENT AND UNCOMMENTED
BROWSER = os.getenv("BROWSER", "chromium")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
# END CRITICAL LINES

# Configure logging (logger is imported from loguru)
logger.add("logs/tests.log", rotation="5 MB", level="INFO")