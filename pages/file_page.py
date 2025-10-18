from config import logger

class FilePage:
    def __init__(self, page, owner, repo):
        self.page = page
        self.owner = owner
        self.repo = repo

    def open_file(self, path):
        url = f"https://github.com/{self.owner}/{self.repo}/blob/main/{path}"
        logger.info("Opening file %s", url)
        self.page.goto(url)
