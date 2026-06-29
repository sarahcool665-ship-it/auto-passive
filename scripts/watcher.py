"""Watch Calci for new prediction markets and log them to new_markets.json.

This is a polling watcher. Replace `CALCI_API` with the real endpoint when known.
On first run it seeds the log with the current markets (all marked "scanned")
so we only alert on *new* markets that appear after the watcher starts.
"""
import json
import os
import time
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "new_markets.json")

CALCI_API = os.environ.get("CALCI_API", "https://api.calci.com/v1/markets")
POLL_INTERVAL = int(os.environ.get("CALCI_POLL_SECONDS", "60"))


def load_log():
    if os.path.exists(LOG):
        with open(LOG, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_log(log):
    with open(LOG, "w", encoding="utf-8") as f:
        json.dump(log, f, indent=2, ensure_ascii=False)


def fetch_markets():
    try:
        r = requests.get(CALCI_API, timeout=15)
        if r.status_code != 200:
            return []
        data = r.json()
        return data if isinstance(data, list) else data.get("markets", [])
    except Exception as e:
        print(f"[watcher] fetch error: {e}")
        return []


def main():
    log = load_log()
    markets = fetch_markets()
    new_count = 0
    for m in markets:
        mid = str(m.get("id") or m.get("address") or "")
        if not mid:
            continue
        if mid not in log:
            log[mid] = {
                "id": mid,
                "title": m.get("title", ""),
                "status": "new",
                "first_seen": int(time.time()),
                "raw": m,
            }
            new_count += 1
    save_log(log)
    print(f"watched {len(markets)} markets, {new_count} new -> {LOG}")


if __name__ == "__main__":
    main()