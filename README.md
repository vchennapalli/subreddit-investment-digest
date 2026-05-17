# subreddit-investment-digest

A personal-use tool that reads publicly-visible posts and well-rated comments
from a configured list of investing-related subreddits, extracts the
investment theses people are discussing, aggregates mentions per ticker, and
produces a weekly markdown digest for the operator's own reading.

**Status:** skeleton / work-in-progress. Module stubs and architecture are
checked in; concrete implementations are local-only while I iterate.

## What it does

For each weekly run:

1. **Ingest.** Pulls the past 7 days of top + hot posts from a configured
   list of subreddits (e.g. `r/SecurityAnalysis`, `r/investing`, `r/stocks`,
   `r/ValueInvesting`). For each post above an upvote threshold, pulls the
   top-rated comments above a separate threshold. Read-only; no posting,
   no voting, no DMs.
2. **Extract.** Uses an LLM to convert each post/comment into a structured
   record: tickers mentioned, sentiment, the author's reasoning summary,
   named catalysts. No PII beyond the public Reddit username, which is
   already public on the original post.
3. **Aggregate.** Groups by ticker, weights by source quality and recency,
   ranks.
4. **Analyze.** For the top few tickers, pulls public financial data
   (yfinance) and asks the LLM to produce an independent risk/reward
   writeup.
5. **Report.** Renders a single markdown file for the operator's reading.

## Why this is built

I'm an individual investor who reads a handful of subreddits weekly to
collect investment ideas. Doing this manually is slow and biased toward
whichever posts I happen to scroll past. This tool automates the collection
and adds an independent fundamental-analysis layer on top, for my own
personal research use.

Output stays on my local machine. The tool does not redistribute, resell,
host, or publish any Reddit content. It produces one markdown file per week
that I read myself.

## Reddit API usage

- **Read-only.** Uses the standard PRAW client in read-only mode.
- **Authenticated as a script-type app** registered to my own Reddit
  account, with my Reddit username in the User-Agent string per Reddit's
  API rules.
- **Polite request volume.** A weekly run pulls roughly a few hundred
  posts and a few thousand comments across ~7 subreddits in total. Well
  under any documented rate limit.
- **No scraping of private subreddits, no circumventing of any access
  control**, no use of unofficial endpoints.
- **No re-publication of Reddit content.** Extracted summaries are for my
  own offline reading and never leave my machine.

## Project layout

```
subreddit-investment-digest/
├── README.md
├── LICENSE              # MIT
├── pyproject.toml       # dependencies (praw, anthropic, yfinance, jinja2, ...)
├── .env.example         # credentials template (real .env is gitignored)
├── config/
│   └── sources.yaml.example   # subreddit list + weights, sample
├── src/
│   ├── ingest.py        # PRAW client + subreddit reader (stub)
│   ├── extract.py       # LLM thesis extraction (stub)
│   ├── aggregate.py     # source-weighted ticker ranking (stub)
│   ├── analyze.py       # independent fundamental analysis (stub)
│   └── report.py        # markdown report renderer (stub)
└── docs/
    └── sample_report.md # example of the weekly output format
```

## License

MIT — see `LICENSE`.

## Not investment advice

Output is for personal research only. Anything the tool produces is not a
recommendation to buy, sell, or hold any security.
