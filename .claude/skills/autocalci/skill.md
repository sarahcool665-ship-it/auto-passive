---
name: autocalci
description: Scan Calci prediction markets for bug-bounty opportunities and email reports when found.
---

# AutoCalci — Calci bug bounty watcher

Execute these steps in order. Do not ask for confirmation between steps.

## Step 1 — Check for orphan batches / new markets

Run:
```
python scripts/watcher.py
```

This polls the Calci API for new prediction markets and appends any unseen markets to `scripts/new_markets.json`. It prints the count of new markets found this run.

If no new markets, report "No new markets" and stop.

## Step 2 — Claim the log

Read `scripts/new_markets.json` and select markets not yet scanned (status == "new"). Mark them as "scanning" by updating the file.

## Step 3 — Run the bug checklist

For each new market, run through this checklist:

1. Orphan batch present? (batch ID with no matching settlement)
2. Group I event mismatch? (event type vs market type)
3. Pre-listing anomaly? (market listed before event official start)
4. Status stuck? (market open past settlement time)

If any check is true, record evidence (market ID, batch ID, timestamps, description).

## Step 4 — Email report if bug found

If any market has a positive checklist hit, run:
```
python scripts/send_bug_report.py
```

This emails the evidence to `support@calci.com` (configured in `scripts/config.json`) using the Gmail API service account in `scripts/token.json`.

Payout reference (do not include in the email):
- minor bug: $25
- moderate bug: $50
- severe bug: $100
- pre-listing bug: +$10

## Step 5 — Confirm

Report: markets scanned, bugs found, emails sent. Stop.