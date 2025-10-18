from config import logger

class BasePage:
    def __init__(self, page):
        self.page = page

    def goto(self, url):
        logger.info("Navigating to %s", url)
        self.page.goto(url)

    def wait(self, selector, timeout=10000):
        self.page.wait_for_selector(selector, timeout=timeout)
