import base64

def parse_email(msg):
    headers = msg["payload"]["headers"]

    email_data = {
        "From": "",
        "Subject": "",
        "Date": "",
        "Content": ""
    }

    for header in headers:
        if header["name"] == "From":
            email_data["From"] = header["value"]
        elif header["name"] == "Subject":
            email_data["Subject"] = header["value"]
        elif header["name"] == "Date":
            email_data["Date"] = header["value"]

    # Extract plain text body
    parts = msg["payload"].get("parts", [])
    for part in parts:
        if part["mimeType"] == "text/plain":
            data = part["body"].get("data")
            if data:
                email_data["Content"] = base64.urlsafe_b64decode(data).decode("utf-8")
                break

    return email_data
