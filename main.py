import os
from dotenv import load_dotenv

# Load variables from the .env file
load_dotenv()

# Retrieve and print variables (masking the token for security)
print("Base URL:", os.getenv("JIRA_BASE_URL"))
print("Email:", os.getenv("JIRA_EMAIL"))

token = os.getenv("JIRA_API_TOKEN")
if token:
    print("Token loaded successfully: " + token[:4] + "..." + token[-4:])
else:
    print("ERROR: Token not found.")