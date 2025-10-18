# import requests
# from config import TEST_TOKEN, TEST_USERNAME, GITHUB_API_URL, logger

# def _request(method, endpoint, **kwargs):
#     headers = {
#         "Authorization": f"token {TEST_TOKEN}",
#         "Accept": "application/vnd.github.v3+json"
#     }
#     url = f"{GITHUB_API_URL}{endpoint}"
#     logger.info("%s %s", method.upper(), url)
#     return requests.request(method, url, headers=headers, **kwargs)

# def get_user():
#     return _request("GET", "/user")

# def create_repo(name):
#     return _request("POST", "/user/repos", json={"name": name, "auto_init": True})

# def delete_repo(username, repo):
#     return _request("DELETE", f"/repos/{username}/{repo}")

# def get_repo_contents(username, repo):
#     return _request("GET", f"/repos/{username}/{repo}/contents")



import requests
from config import TEST_TOKEN, TEST_USERNAME, GITHUB_API_URL, logger

def _request(method, endpoint, **kwargs):
    """
    Make a GitHub API request with Authorization using PAT.
    """
    headers = {
        "Authorization": f"token {TEST_TOKEN}",  # Must be Personal Access Token
        "Accept": "application/vnd.github.v3+json"
    }

    url = f"{GITHUB_API_URL}{endpoint}"
    logger.info("%s %s", method.upper(), url)

    try:
        response = requests.request(method, url, headers=headers, **kwargs)
        if response.status_code >= 400:
            logger.error("GitHub API error: %s %s", response.status_code, response.text)
        return response
    except requests.RequestException as e:
        logger.exception("Request failed: %s", e)
        raise

# API helper functions

def get_user():
    """Get authenticated user info"""
    return _request("GET", "/user")

def create_repo(name):
    """Create a repository for authenticated user"""
    data = {"name": name, "auto_init": True}
    return _request("POST", "/user/repos", json=data)

def delete_repo(username, repo):
    """Delete a repository"""
    return _request("DELETE", f"/repos/{username}/{repo}")

def get_repo_contents(username, repo):
    """Get repository contents"""
    return _request("GET", f"/repos/{username}/{repo}/contents")
