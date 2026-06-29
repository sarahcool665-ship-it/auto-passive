#!/usr/bin/env bash
# AutoMail loop — fetch HN top 5 and email every SLEEP seconds.
# Adjust SLEEP: 60 = 1min, 3600 = 1h, 86400 = 1day.
SLEEP="${1:-60}"

# Optional: Claude system prompt tweaks
# export CLAUDE_SYSTEM_PROMPT="..."

echo "[loop] AutoMail every ${SLEEP}s. Ctrl+C to stop."
while true; do
  claude -p "/automail"
  echo "[loop] sleeping ${SLEEP}s..."
  sleep "$SLEEP"
done