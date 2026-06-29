---
name: automail
description: Fetch top 5 Hacker News posts and email them as a digest using Gmail API.
---

# AutoMail — Hacker News digest

Execute these steps in order. Do not ask for confirmation between steps.

## Step 1 — Fetch top 5 Hacker News posts

Run:
```
python scripts/fetch.py
```

This pulls the current top 5 stories from the Hacker News Firebase API and writes them to `scripts/news.json` as an array of `{title, url, score}` objects.

After running, read `scripts/news.json` and confirm the 5 posts were collected.

## Step 2 — Send the digest email

Run:
```
python scripts/send_report.py
```

This reads `scripts/news.json`, builds an HTML email body with the 5 posts (title as a clickable link, score), and sends it to the recipient configured in `scripts/config.json` using the Gmail API service account in `scripts/token.json`.

After running, confirm "Email sent" was printed.

## Step 3 — Confirm

Report: number of posts emailed, recipient, and timestamp. Stop.