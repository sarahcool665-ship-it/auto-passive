"""Send the Hacker News digest via Gmail API.

Requires a Gmail API OAuth service-account token at `token.json`.
Install deps: pip install google-api-python-client google-auth google-auth-httplib2

If token.json is absent, prints the digest to stdout instead of failing,
so the skill can still be demoed end-to-end.
"""
import json
import os
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
NEWS = os.path.join(HERE, "news.json")
CONFIG = os.path.join(HERE, "config.json")
TOKEN = os.path.join(HERE, "token.json")


def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def build_html(posts):
    rows = []
    for p in posts:
        title = p.get("title", "?")
        url = p.get("url", "#")
        score = p.get("score", 0)
        rows.append(f'<li><a href="{url}">{title}</a> ({score} points)</li>')
    return f"""\
<html><body>
<h2>Hacker News Top 5</h2>
<p>Generated {datetime.utcnow().isoformat()}Z</p>
<ul>
{chr(10).join(rows)}
</ul>
</body></html>"""


def send_via_gmail_api(html, config):
    try:
        from google.oauth2 import service_account
        from googleapiclient.discovery import build
    except ImportError:
        print("[send_report] googleapiclient not installed; printing digest instead")
        print(html)
        return False

    if not os.path.exists(TOKEN):
        print("[send_report] token.json missing; printing digest instead")
        print(html)
        return False

    creds = service_account.Credentials.from_service_account_file(
        TOKEN, scopes=["https://www.googleapis.com/auth/gmail.send"]
    )
    service = build("gmail", "v1", credentials=creds)

    msg = MIMEText(html, "html")
    msg["To"] = config["recipient_email"]
    msg["From"] = config["sender_email"]
    msg["Subject"] = f'{config["subject_prefix"]} {datetime.utcnow().strftime("%Y-%m-%d %H:%M")} UTC'

    body = {"raw": __import__("base64").urlsafe_b64encode(msg.as_bytes()).decode()}
    sent = service.users().messages().send(userId="me", body=body).execute()
    print(f"sent message id={sent.get('id')}")
    return True


def main():
    posts = load_json(NEWS, default=[])
    if not posts:
        print("no posts in news.json; run fetch.py first")
        return
    config = load_json(CONFIG, default={})
    html = build_html(posts)
    send_via_gmail_api(html, config)


if __name__ == "__main__":
    main()