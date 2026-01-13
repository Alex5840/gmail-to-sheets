import json
import os
from gmail_service import get_gmail_service
from email_parser import parse_email
from sheets_service import append_to_sheet
from config import STATE_FILE

service = get_gmail_service()

# Load state
if os.path.exists(STATE_FILE):
    with open(STATE_FILE, "r") as f:
        state = json.load(f)
else:
    state = {"processed_ids": []}

processed_ids = set(state["processed_ids"])

results = service.users().messages().list(
    userId="me",
    labelIds=["INBOX", "UNREAD"]
).execute()

messages = results.get("messages", [])

for msg in messages:
    msg_id = msg["id"]

    if msg_id in processed_ids:
        continue

    full_msg = service.users().messages().get(
        userId="me",
        id=msg_id,
        format="full"
    ).execute()

    data = parse_email(full_msg)

    row = [
        data["From"],
        data["Subject"],
        data["Date"],
        data["Content"]
    ]

    append_to_sheet(service._http.credentials, row)

    # Mark email as read
    service.users().messages().modify(
        userId="me",
        id=msg_id,
        body={"removeLabelIds": ["UNREAD"]}
    ).execute()

    processed_ids.add(msg_id)

# Save state
with open(STATE_FILE, "w") as f:
    json.dump({"processed_ids": list(processed_ids)}, f)

print("Done. Emails processed:", len(processed_ids))
