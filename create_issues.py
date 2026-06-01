import requests
from requests.auth import HTTPBasicAuth
import os
from dotenv import load_dotenv

# Load variables from the .env file into the environment
load_dotenv()

# 1. Setup Credentials & URL
BASE_URL = os.getenv("JIRA_BASE_URL")
EMAIL = os.getenv("JIRA_EMAIL")
API_TOKEN = os.getenv("JIRA_API_TOKEN")

# Sanity check to prevent confusing network errors
if not BASE_URL or not EMAIL or not API_TOKEN:
    raise ValueError("Missing environment variables! Please check your .env file.")

URL = f"{BASE_URL}/rest/api/2/issue"
auth = HTTPBasicAuth(EMAIL, API_TOKEN)
headers = {"Accept": "application/json", "Content-Type": "application/json"}

# 2. Define the Ticket Data
new_issue_payload = {
    "fields": {
        "project": {"key": "SCRUM"},
        "summary": "Automated ticket via Python!",
        "description": "We successfully created this using the Jira API v2.",
        "issuetype": {"name": "Task"},
    }
}

# 3. Send the POST Request
response = requests.post(
    URL,
    json=new_issue_payload,
    headers=headers,
    auth=auth,
)

# 4. Check the Result
if response.status_code == 201:
    # HTTP 201 means "Successfully Created"
    created_issue = response.json()
    print(f"Success! Created issue: {created_issue.get('key')}")
else:
    # If something goes wrong, print the error details for troubleshooting
    print(f"Failed to create issue. Status code: {response.status_code}")
    print("Error details:", response.text)
