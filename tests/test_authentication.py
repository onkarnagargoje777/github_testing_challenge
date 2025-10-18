import pytest
from api.github_api import get_user
from config import TEST_USERNAME, logger

def test_api_authentication():
    """Part 1.2: Token authentication via API"""
    logger.info("Testing API token authentication")
    r = get_user()
    assert r.status_code == 200, f"Auth failed: {r.status_code} {r.text}"
    data = r.json()
    assert data.get("login") == TEST_USERNAME, "Returned username does not match TEST_USERNAME"
    logger.info("API authentication successful for %s", data.get("login"))
