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
query = {
    "jql": 'project = "API Testing"',
    "fields": "summary,description,assignee,status,priority,created,updated,dueDate",
}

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

# Define the name of the file you want to create or overwrite
output_filename = "jira_api_results.json"

# Open the file in write mode ("w")
with open(output_filename, "w", encoding="utf-8") as file:

    if response.status_code == 200:
        print(f"Success! Data retrieved and written to {output_filename}")

        # json.dump() writes the JSON object directly to the file object
        json.dump(response.json(), file, indent=4)

    else:
        print(f"Error connecting to Jira. Writing error details to {output_filename}")

        try:
            # Try to write the error as formatted JSON
            json.dump(response.json(), file, indent=4)

        except ValueError:
            # If the response isn't valid JSON, write the raw text string
            file.write("Raw response:\n")
            file.write(response.text)
