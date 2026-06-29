"""Send a bug report email to Calci support when a bug is found.

Reads new_markets.json, collects markets with status "new" that have a positive
checklist hit (simulated here), and emails the evidence.
"""
import json
import os
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "new_markets.json")
CONFIG = os.path.join(HERE, "config.json")
TOKEN = os.path.join(HERE, "token.json")


def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def run_checklist(market):
    """Simulated bug checks. Replace with real Calci validation logic."""
    hits = []
    raw = market.get("raw", {})
    if raw.get("orphan_batch"):
        hits.append("orphan batch present")
    if raw.get("group_i_mismatch"):
        hits.append("Group I event mismatch")
    if raw.get("pre_listing"):
        hits.append("pre-listing anomaly")
    if raw.get("status_stuck"):
        hits.append("status stuck past settlement")
    return hits


def main():
    log = load_json(LOG, default={})
    config = load_json(CONFIG, default={})
    bugs = []
    for mid, m in log.items():
        if m.get("status") != "new":
            continue
        hits = run_checklist(m)
        if hits:
            bugs.append({"id": mid, "title": m.get("title", ""), "hits": hits})
            m["status"] = "bug_found"
        else:
            m["status"] = "scanned"
    with open(LOG, "w", encoding="utf-8") as f:
        json.dump(log, f, indent=2, ensure_ascii=False)

    if not bugs:
        print("no bugs found")
        return

    print(f"found {len(bugs)} bug(s):")
    for b in bugs:
        print(f"  market {b['id']} ({b['title']}): {', '.join(b['hits'])}")

    # Try Gmail send
    try:
        from google.oauth2 import service_account
        from googleapiclient.discovery import build
        from email.mime.text import MIMEText
        import base64

        if not os.path.exists(TOKEN):
            print("[send_bug_report] token.json missing; skipping email")
            return
        creds = service_account.Credentials.from_service_account_file(
            TOKEN, scopes=["https://www.googleapis.com/auth/gmail.send"]
        )
        service = build("gmail", "v1", credentials=creds)
        body_lines = []
        for b in bugs:
            body_lines.append(f"Market {b['id']} ({b['title']}): {', '.join(b['hits'])}")
        body = "Bug report from AutoCalci watcher:\n\n" + "\n".join(body_lines)
        msg = MIMEText(body)
        msg["To"] = config.get("calci_report_to", "support@calci.com")
        msg["From"] = config.get("sender_email", "autocalci@example.com")
        msg["Subject"] = f"[AutoCalci] {len(bugs)} bug(s) found {datetime.utcnow().isoformat()}Z"
        raw = {"raw": base64.urlsafe_b64encode(msg.as_bytes()).decode()}
        sent = service.users().messages().send(userId="me", body=raw).execute()
        print(f"bug report email sent id={sent.get('id')}")
    except Exception as e:
        print(f"[send_bug_report] email send failed ({e}); bugs logged to {LOG}")


if __name__ == "__main__":
    main()