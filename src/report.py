"""Stage 5: render the weekly markdown digest.

Combines the aggregated community view, the blind independent analysis, and
a final synthesis pass (which is the only stage that sees both views) into
a single markdown file under data/reports/. The operator reads this file
locally; it is never published or transmitted anywhere.
"""

from __future__ import annotations


def synthesize(community: dict, independent: dict) -> dict:
    """Reconcile the community and independent views per ticker."""
    raise NotImplementedError("stub")


def run(config: dict) -> str:
    """Render the weekly markdown report. Returns the output path."""
    raise NotImplementedError("stub")
