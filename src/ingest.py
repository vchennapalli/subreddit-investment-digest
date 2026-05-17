"""Stage 1: ingest posts and well-rated comments from configured subreddits.

Uses PRAW in read-only mode. Authenticates as a registered script-type Reddit
app with a User-Agent string that includes the operator's Reddit username,
per Reddit's API rules. No posting, voting, DM, or write actions of any kind.
"""

from __future__ import annotations


def build_client():
    """Return a configured read-only PRAW Reddit client.

    Reads REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, and REDDIT_USER_AGENT from
    the environment. Returns a praw.Reddit instance.
    """
    raise NotImplementedError("stub")


def fetch_subreddit(client, subreddit_name: str, weight: float, *, lookback_days: int,
                    min_post_score: int, min_comment_score: int,
                    top_comments_per_post: int) -> list[dict]:
    """Fetch posts above min_post_score and their top-rated comments above
    min_comment_score over the lookback window, returning a list of normalized
    items: {id, source_type, subreddit, parent_id, author, title, text, url,
    score, created_utc, source_weight}.
    """
    raise NotImplementedError("stub")


def run(config: dict) -> int:
    """Run ingest across all configured subreddits, write JSONL to disk.

    Returns the number of items written.
    """
    raise NotImplementedError("stub")
