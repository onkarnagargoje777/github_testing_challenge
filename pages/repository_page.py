from config import GITHUB_WEB_URL, logger


class RepositoryPage:
    def __init__(self, page):
        self.page = page

    def navigate_to_new_repo(self):
        """Navigate to new repository creation page"""
        logger.info("Navigating to new repository creation page")
        self.page.goto(f"{GITHUB_WEB_URL}/new")

    def create_repository(self, repo_name):
        """Create a new repository via UI"""
        logger.info("Creating repository %s via UI", repo_name)
        self.page.fill("input[name='repository[name]']", repo_name)
        self.page.click("button.first-in-line")
        self.page.wait_for_load_state("networkidle")

    def delete_repository(self, username, repo_name):
        """Navigate and delete a repository via UI"""
        delete_url = f"{GITHUB_WEB_URL}/{username}/{repo_name}/settings"
        logger.info("Deleting repository via UI: %s", delete_url)
        self.page.goto(delete_url)
        self.page.click("summary[aria-label='Delete this repository']")
        confirm_box = f"{username}/{repo_name}"
        self.page.fill("input[name='verify']", confirm_box)
        self.page.click("button.btn-danger")
        self.page.wait_for_load_state("networkidle")
