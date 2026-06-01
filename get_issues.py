import os
import requests
import json
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

BASE_URL = os.getenv("JIRA_BASE_URL")
EMAIL = os.getenv("JIRA_EMAIL")
API_TOKEN = os.getenv("JIRA_API_TOKEN")

# Set up Basic Auth
auth = HTTPBasicAuth(EMAIL, API_TOKEN)

# Tell the server we want JSON data returned
headers = {"Accept": "application/json"}

url = f"{BASE_URL}/rest/api/2/search/jql"

# Define a simple JQL query targeting the new board
query = {"jql": 'project = "API Testing"'}

# Send the GET request
response = requests.get(url, headers=headers, params=query, auth=auth, timeout=20)

# Print the HTTP status code and the raw JSON response
print(f"Status Code: {response.status_code}")

if response.status_code == 200:
    print("Success! Data retrieved:")
    print(json.dumps(response.json(), indent=4))
else:
    print("Error connecting to Jira.")
    try:
        print("Error details:")
        print(json.dumps(response.json(), indent=4))
    except ValueError:
        print("Raw response:")
        print(response.text)
