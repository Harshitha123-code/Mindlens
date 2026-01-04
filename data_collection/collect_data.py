import pandas as pd
import gspread
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials
import os

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets.readonly",
    "https://www.googleapis.com/auth/drive.readonly"
]

print("Starting Google OAuth login...")

if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)
else:
    flow = InstalledAppFlow.from_client_secrets_file("oauth_credentials.json", SCOPES)
    creds = flow.run_local_server(port=0)
    with open("token.json", "w") as token:
        token.write(creds.to_json())

client = gspread.authorize(creds)

sheet = client.open("MindLens_Data").sheet1
data = sheet.get_all_records()

df = pd.DataFrame(data)

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT_DIR, "student_data.csv")

print("Saving file to:", CSV_PATH)
df.to_csv(CSV_PATH, index=False)

print("File saved successfully.")
print(df.head())
