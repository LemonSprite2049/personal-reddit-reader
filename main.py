"""
Personal Reddit Reader

A small, private, non-commercial, read-only script for organizing recent Reddit posts
from a limited set of personally configured subreddits.

This file is intentionally minimal. It demonstrates the intended access pattern:
- OAuth-authenticated API access
- Read-only requests
- Small allowlist of subreddits
- Low request volume
- Local-only output
"""

import json
import os
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List

import praw
from dotenv import load_dotenv


CONFIG_PATH = Path("config.json")
OUTPUT_PATH = Path("data/reading_queue.json")


@dataclass
class RedditPost:
    post_id: str
    title: str
    subreddit: str
    author: str
    created_utc: float
    permalink: str
    url: str
    score: int

    def to_dict(self) -> Dict[str, Any]:
        return {
            "post_id": self.post_id,
            "title": self.title,
            "subreddit": self.subreddit,
            "author": self.author,
            "created_utc": self.created_utc,
            "permalink": self.permalink,
            "url": self.url,
            "score": self.score,
        }


def load_config() -> Dict[str, Any]:
    if not CONFIG_PATH.exists():
        raise FileNotFoundError(
            "Missing config.json. Copy config.example.json to config.json and edit it."
        )

    with CONFIG_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def create_reddit_client() -> praw.Reddit:
    load_dotenv()

    client_id = os.getenv("REDDIT_CLIENT_ID")
    client_secret = os.getenv("REDDIT_CLIENT_SECRET")
    username = os.getenv("REDDIT_USERNAME")

    if not client_id or not client_secret or not username:
        raise EnvironmentError(
            "Missing required environment variables. "
            "Please set REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, and REDDIT_USERNAME."
        )

    user_agent = os.getenv(
        "REDDIT_USER_AGENT",
        f"python:personal-reddit-reader:v0.1 (by /u/{username})",
    )

    return praw.Reddit(
        client_id=client_id,
        client_secret=client_secret,
        user_agent=user_agent,
    )


def fetch_recent_posts(reddit: praw.Reddit, subreddit_name: str, limit: int) -> List[RedditPost]:
    subreddit = reddit.subreddit(subreddit_name)
    posts: List[RedditPost] = []

    for submission in subreddit.new(limit=limit):
        author_name = str(submission.author) if submission.author else "[deleted]"

        posts.append(
            RedditPost(
                post_id=submission.id,
                title=submission.title,
                subreddit=str(submission.subreddit),
                author=author_name,
                created_utc=float(submission.created_utc),
                permalink=f"https://www.reddit.com{submission.permalink}",
                url=submission.url,
                score=int(submission.score),
            )
        )

    return posts


def save_reading_queue(posts: List[RedditPost]) -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    existing: Dict[str, Dict[str, Any]] = {}
    if OUTPUT_PATH.exists():
        with OUTPUT_PATH.open("r", encoding="utf-8") as f:
            existing_items = json.load(f)
            existing = {item["post_id"]: item for item in existing_items}

    for post in posts:
        existing[post.post_id] = post.to_dict()

    ordered_items = sorted(
        existing.values(),
        key=lambda item: item["created_utc"],
        reverse=True,
    )

    with OUTPUT_PATH.open("w", encoding="utf-8") as f:
        json.dump(ordered_items, f, indent=2, ensure_ascii=False)


def main() -> None:
    config = load_config()
    reddit = create_reddit_client()

    subreddits = config.get("subreddits", [])
    posts_per_subreddit = int(config.get("posts_per_subreddit", 25))
    delay_seconds = float(config.get("delay_seconds_between_requests", 2))

    all_posts: List[RedditPost] = []

    for subreddit_name in subreddits:
        print(f"Fetching recent posts from r/{subreddit_name}...")
        posts = fetch_recent_posts(reddit, subreddit_name, posts_per_subreddit)
        all_posts.extend(posts)

        # Low-volume usage: pause between requests to avoid unnecessary load.
        time.sleep(delay_seconds)

    save_reading_queue(all_posts)
    print(f"Saved {len(all_posts)} fetched posts to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
