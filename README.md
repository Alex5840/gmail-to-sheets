# Gmail to Google Sheets Automation

## 👤 Author
**Alex**

## 📌 Overview
This project is a Python automation that reads unread emails from a Gmail inbox using the Gmail API and logs them into a Google Sheet using the Google Sheets API.

## 🏗️ Architecture
Gmail Inbox → Gmail API → Python Script → Google Sheets API → Google Sheet

*(Architecture diagram included in /proof folder)*

## 🔐 Authentication
OAuth 2.0 (Desktop App) is used to securely access Gmail and Google Sheets.  
No service accounts are used, as Gmail API does not support them for personal inboxes.

## ⚙️ How It Works
1. Authenticates user via OAuth 2.0
2. Fetches unread emails from Inbox
3. Extracts sender, subject, date, and body
4. Appends data to Google Sheet
5. Marks emails as read
6. Stores processed email IDs to prevent duplicates

## 🧠 State Management & Duplicate Prevention
Processed Gmail message IDs are stored in a local `state.json` file.  
Since Gmail message IDs are immutable and unique, this guarantees that emails are never processed twice even if the script is re-run.

## 🚧 Challenges Faced
Handling Gmail OAuth setup and parsing multipart email bodies was challenging.  
This was solved by carefully configuring OAuth scopes and prioritizing plain-text MIME parts.

## ⚠️ Limitations
- HTML-only emails may have empty body content
- Pagination is not handled beyond initial batch

## ▶️ How to Run
```bash
pip install -r requirements.txt
python src/main.py
