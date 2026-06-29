#!/usr/bin/env bash
# AutoCalci loop — scan Calci markets for bug-bounty opportunities every SLEEP seconds.
SLEEP="${1:-60}"

echo "[loop] AutoCalci every ${SLEEP}s. Ctrl+C to stop."
while true; do
  claude -p "/autocalci"
  echo "[loop] sleeping ${SLEEP}s..."
  sleep "$SLEEP"
done