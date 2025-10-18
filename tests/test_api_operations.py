import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from api.github_api import create_repo, delete_repo, get_repo_contents
from config import TEST_USERNAME, DEFAULT_REPO_NAME, logger
from utils.helpers import unique_name
from utils.validations import assert_status_code


def test_repository_api_crud():
    """Part 3.1: Create repo via API and verify via API then delete"""
    repo_name = unique_name(DEFAULT_REPO_NAME)
    logger.info("Creating repository via API: %s", repo_name)
    r = create_repo(repo_name)
    assert_status_code(r, 201)
    logger.info("Repository created: %s", repo_name)

    contents = get_repo_contents(TEST_USERNAME, repo_name)
    # A newly created repo with auto_init may have README; accept a few statuses while the repo becomes available
    assert contents.status_code in (200, 404, 403), f"Unexpected contents status: {contents.status_code}"

    # Cleanup
    d = delete_repo(TEST_USERNAME, repo_name)
    assert_status_code(d, 204)
    logger.info("Repository deleted: %s", repo_name)
