# Auto-Passive (Claude Code automation pipeline)

Reproduction of the YouTube tutorial architecture: run Claude Code skills headlessly in a while-loop for 24/7 automation.

## Structure

```
auto-passive/
├── .claude/
│   ├── settings.json          # permissions for the bash commands the skills run
│   └── skills/
│       ├── automail/skill.md  # Hacker News → Gmail digest
│       └── autocalci/skill.md # Calci bug bounty watcher
└── scripts/
    ├── config.json            # recipient/sender emails
    ├── fetch.py              # HN top 5 → news.json
    ├── send_report.py        # news.json → Gmail
    ├── watcher.py            # Calci API → new_markets.json
    ├── send_bug_report.py    # bug evidence → support@calci.com
    ├── run_loop.sh           # while true; do claude -p "/automail"; sleep 60; done
    └── run_loop_calci.sh     # while true; do claude -p "/autocalci"; sleep 60; done
```

## Setup

```powershell
# 1. Python deps (for Gmail sending)
pip install google-api-python-client google-auth google-auth-httplib2 requests

# 2. Put your Gmail service account at scripts/token.json
#    (Google Cloud Console → IAM → Service Accounts → create key → JSON)

# 3. Edit scripts/config.json with your email addresses

# 4. Start the loop (in a terminal, NOT inside Claude Code)
bash scripts/run_loop.sh 60        # AutoMail every 60s
bash scripts/run_loop_calci.sh 60 # AutoCalci every 60s
```

## How it works

1. `while true; do claude -p "/skillname"; sleep N; done` runs Claude Code in **print mode** (headless, no UI).
2. The skill file lists bash commands. `settings.json` pre-authorizes them so no confirmation prompts interrupt the loop.
3. Each iteration: skill executes its steps → sleeps N seconds → repeats. Runs 24/7 until you Ctrl+C.

## Adjust timing

- `run_loop.sh 60` → every 1 minute
- `run_loop.sh 3600` → every 1 hour
- `run_loop.sh 86400` → every 1 day

## Is this passive income?

No. It's **automated active income** at best:
- AutoMail generates $0 (it's a digest, not a monetization path)
- AutoCalci only pays if you find *real* bugs that Calci validates — the automation just scans, the payout is per-confirmation
- Costs tokens + electricity to run 24/7

True passive income would be GitHub Sponsors / Open Collective recurring donations (already wired into `~/bounty-platform/donations.py`).