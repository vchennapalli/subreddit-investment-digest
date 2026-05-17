"""Stage 2: extract structured investment theses from ingested items.

For each post or comment, an LLM call produces a record:
  - tickers mentioned (filtered against a whitelist to drop $USD/$IT noise)
  - sentiment (bull/bear/neutral)
  - thesis_summary (the author's reasoning, not ours)
  - thesis_type (fundamental, technical, momentum, macro, catalyst, ...)
  - specific_catalysts (named events)
  - conviction_signals (cues that the author has done homework)
  - source_quality_hints (analytical-rigor observations)

System prompt and tool schema are reused across the batch, so prompt caching
is applied for cost efficiency.
"""

from __future__ import annotations


def extract_batch(items: list[dict]) -> list[dict]:
    """Run a single LLM call over a batch of items, return extractions."""
    raise NotImplementedError("stub")


def run(config: dict) -> int:
    """Read ingested JSONL, run extraction in batches, write extractions.jsonl."""
    raise NotImplementedError("stub")
