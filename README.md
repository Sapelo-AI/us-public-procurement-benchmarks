---
license: cc-by-4.0
task_categories:
  - tabular-regression
  - tabular-classification
language:
  - en
tags:
  - government-contracting
  - public-procurement
  - govcon
  - bid-tabulations
  - federal-contracts
  - sled
  - economics
pretty_name: 2026 US Public Procurement & Bidding Competition Benchmark Dataset (BidAuthor)
size_categories:
  - 1K<n<10K
---

# 2026 US Public Procurement & Bidding Competition Benchmark Dataset

Published by **[BidAuthor Public Procurement Index](https://bidauthor.com/research-data)** under **CC BY 4.0**.

## Summary

This open dataset summarizes empirical US federal, state, county, municipal, transit, and school-district bidding competition across all 50 US states, derived from real public bid tabulations, contract awards, and open solicitations indexed by BidAuthor.

- **Full Interactive Benchmark Report:** https://bidauthor.com/reports/2026-us-government-bidding-benchmark
- **Live Research Data & State Downloads:** https://bidauthor.com/research-data
- **Free Interactive GovCon Calculators (19 tools):** https://bidauthor.com/tools
- **Open Public MCP Server (16 read-only GovCon tools):** https://bidauthor.com/agents (`https://api.bidauthor.com/mcp/public`)

## Files

- `national_us_bidding_benchmarks_2026.csv`: State-by-state and national bidding competition metrics (bidder counts, median low-to-second bid spreads, engineer estimate deltas, open solicitations, and award totals).
- `national_us_bidding_benchmarks_2026.json`: Full structured JSON version with methodology metadata, state rankings, and national distributions.

## Citation

If you use this dataset in research, journalism, pricing models, or benchmarks, please cite:

> BidAuthor Public Procurement Index (2026). *2026 US Public Procurement & Bidding Competition Benchmark Dataset*. Available at https://bidauthor.com/reports/2026-us-government-bidding-benchmark (Licensed under CC BY 4.0).


## 2026 National Snapshot

- **Open solicitations indexed:** 42,511 (25,583 due within 30 days) across 11,142 public buyers
- **Tabulated bids analyzed:** 14,049 public bid tabulations
- **Average bidders per bid:** 5.24 (median 3.0)
- **Median low-to-second bid spread:** 10.2% across 9,900 comparable multi-bidder tabulations
- **Contract awards tracked:** $395.2B+ across federal and SLED buyers
- **Expiring recompetes tracked:** $15.29B+

## Quickstart (Python)

```bash
python3 quickstart.py
```

Or query live solicitations, agencies, and bid tabulations directly via the open MCP server:

- **MCP Endpoint:** `https://api.bidauthor.com/mcp/public`
- **MCP Repo:** https://github.com/Sapelo-AI/bidauthor-govcon-mcp
- **Live Benchmarks:** https://bidauthor.com/reports/2026-us-government-bidding-benchmark
