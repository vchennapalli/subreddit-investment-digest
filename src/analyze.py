"""Stage 4: independent fundamental analysis for the top-ranked tickers.

Critically, the LLM call at this stage does NOT see the community theses
from earlier stages. It analyzes the company from first principles using
only public financial data (yfinance) plus the LLM's own knowledge of the
business and its industry. Avoiding anchoring on community sentiment is
the primary reason for the staged architecture.

Output per ticker includes: bull thesis, bear thesis, DCF assumptions and
sensitivity, comparable companies, catalysts, ranked risks, three-scenario
price targets with probabilities, risk/reward summary, rating, confidence.
"""

from __future__ import annotations


def fetch_financials(ticker: str) -> dict:
    """Pull public financial data for a ticker via yfinance."""
    raise NotImplementedError("stub")


def analyze_one(ticker: str, snapshot: dict) -> dict:
    """Run blind independent analysis. Returns structured analysis dict."""
    raise NotImplementedError("stub")


def run(config: dict) -> int:
    """Analyze top-N tickers from ranked_tickers.json, write analyses.json."""
    raise NotImplementedError("stub")
