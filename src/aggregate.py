"""Stage 3: aggregate extracted theses per ticker.

Score per item = source_weight
  * (comment_factor if comment else 1.0)
  * recency_decay(age_days, half_life)
  * conviction_bonus
  * mild log-scale upvote factor

Per ticker we record mention_count, weighted_score, sentiment split,
the catalyst histogram, and the top theses sorted by item weight.
Tickers below min_mentions are dropped to reduce noise.
"""

from __future__ import annotations


def run(config: dict) -> dict:
    """Read extractions.jsonl, write ranked_tickers.json. Return ranking dict."""
    raise NotImplementedError("stub")
