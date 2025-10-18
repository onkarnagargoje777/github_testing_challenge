# GitHub Full-Stack QA Automation Challenge

This project implements a comprehensive, full-stack automation suite for **GitHub.com**, covering UI, API, Authentication, and Cross-Platform requirements set out in the QA Automation Challenge. The suite is built using **Python, Playwright**, and the **Requests** library, adhering to Page Object Model (POM) and logging best practices.

## Key Features and Covered Requirements

The automation suite validates the core GitHub user journey across multiple areas:

| Area | Requirements Met |
| :--- | :--- |
| **Part 1: Authentication & Session** | Successful UI login and logout flows, session persistence across browser sessions, and robust API token authentication (valid/invalid token handling). |
| **Part 2: UI Repository Operations** | Full Repository **CRUD** (Create, Update, Delete) via the UI, file upload and editing, and form validation (required fields, naming rules). |
| **Part 3: API Testing & Consistency** | **Data Consistency:** Verification that data created via the UI can be fetched via the API, and vice-versa. Robust API error handling (404, 403, 422). |
| **Part 4: Cross-Platform** | Core user journey tested across multiple browsers (Chromium, Firefox, WebKit) using Playwright's cross-browser compatibility features. |
| **Code Quality** | Implemented using the **Page Object Model (POM)** for UI abstraction, proper error handling and logging, and clean, readable code. |

## Setup and Execution

### 1. Prerequisites

* **Python 3.12+**
* **A GitHub Account** (free account is sufficient)
* **Personal Access Token (PAT)** with `repo` scope permissions.

### 2. Installation

1.  Clone this repository:
    ```bash
    git clone <repository_url>
    cd <repository-name>
    ```
2.  Install required Python packages:
    ```bash
    pip install -r requirements.txt
    ```
3.  Install Playwright browser drivers:
    ```bash
    playwright install
    ```

### 3. Configuration

**Security Note:** Credentials must **never** be committed to the repository. Use environment variables.

1.  Create a file named **`.env`** in the project root.
2.  Copy the structure from the **`.env.example`** file and fill in your actual GitHub account information:

    ```env
    # .env file (DO NOT COMMIT THIS FILE)
    GITHUB_USERNAME=your-test-github-username
    GITHUB_TOKEN=ghp_your_personal_access_token_for_api_with_repo_scope
    GITHUB_UI_PASSWORD=YourActualGitHubPasswordForUI
    DEFAULT_REPO_NAME=qa-automation-test-repo
    BROWSER=chromium
    HEADLESS=true
    ```

### 4. Running the Tests

Execute the full test suite using Pytest. The `--v` flag enables verbose output.

```bash
pytest -v