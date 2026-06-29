"""Fetch top 5 Hacker News posts and save to news.json."""
import json
import os
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "news.json")
TOP_N = 5


def fetch_top_ids(n):
    r = requests.get("https://hacker-news.firebaseio.com/v0/topstories.json", timeout=15)
    r.raise_for_status()
    return r.json()[:n]


def fetch_item(item_id):
    r = requests.get(f"https://hacker-news.firebaseio.com/v0/item/{item_id}.json", timeout=15)
    r.raise_for_status()
    return r.json()


def main():
    posts = []
    for pid in fetch_top_ids(TOP_N):
        item = fetch_item(pid)
        posts.append({
            "id": item.get("id"),
            "title": item.get("title", "(no title)"),
            "url": item.get("url", f"https://news.ycombinator.com/item?id={pid}"),
            "score": item.get("score", 0),
        })
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(posts, f, indent=2, ensure_ascii=False)
    print(f"fetched {len(posts)} posts -> {OUT}")
    for p in posts:
        print(f"  [{p['score']}] {p['title']}")


if __name__ == "__main__":
    main()