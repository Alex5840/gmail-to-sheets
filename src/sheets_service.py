from googleapiclient.discovery import build
from config import SPREADSHEET_ID, SHEET_NAME

def append_to_sheet(creds, row):
    service = build("sheets", "v4", credentials=creds)

    service.spreadsheets().values().append(
        spreadsheetId=SPREADSHEET_ID,
        range=SHEET_NAME,
        valueInputOption="RAW",
        body={"values": [row]}
    ).execute()
