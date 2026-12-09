# U.S. Public Procurement Benchmark Datasets

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

Versioned, aggregated summary datasets measuring U.S. federal, state, county, municipal, and education public procurement activity, bidding competition, and small business set-aside participation across all 50 states + DC (51 jurisdictions).

Published by **[BidAuthor](https://bidauthor.com)** under **Creative Commons Attribution 4.0 International (CC BY 4.0)**.

- **Frozen Snapshot Date:** `2026-12-09` (Release `v2026.12.09`)
- **Live Research Data Hub:** https://bidauthor.com/research-data
- **State Procurement Rankings Report:** https://bidauthor.com/reports/state-procurement-rankings
- **U.S. Government Contracting Statistics Report:** https://bidauthor.com/reports/government-contracting-statistics
- **Small Business Set-Aside Statistics Report:** https://bidauthor.com/reports/small-business-govcon-statistics

---

## Frozen Snapshot Overview (`data/2026-12-09/`)

This repository contains strictly aggregated, public-interest statistical summary tables derived from publicly published U.S. federal, state, county, and municipal procurement notices, bid tabulations, and contract award records. It contains no raw solicitation dumps, vendor contact lists, or personally identifiable information.

| File | Rows | Columns | Unit of Observation | Canonical Live Report |
| --- | ---: | ---: | --- | --- |
| [`data/2026-12-09/us_state_procurement_rankings.csv`](data/2026-12-09/us_state_procurement_rankings.csv) | 51 | 20 | 50 states + DC (51 jurisdictions) | [State Procurement Rankings](https://bidauthor.com/reports/state-procurement-rankings) |
| [`data/2026-12-09/us_govcon_statistics.csv`](data/2026-12-09/us_govcon_statistics.csv) | 62 | 10 | National, sector, state, federal agency, NAICS, deadline, and program aggregates | [Government Contracting Statistics](https://bidauthor.com/reports/government-contracting-statistics) |
| [`data/2026-12-09/us_small_business_set_aside_statistics.csv`](data/2026-12-09/us_small_business_set_aside_statistics.csv) | 39 | 10 | National, program, state, and NAICS small business set-aside aggregates | [Small Business Set-Aside Statistics](https://bidauthor.com/reports/small-business-govcon-statistics) |

### Snapshot Highlights (`2026-12-09`)

- **National solicitation volume:** 56,663 active U.S. open solicitations across 13,003 buying agencies, split between 18,080 federal notices (31.9%, median response window 13.0 days) and 38,583 state, local, and education (SLED) notices (68.1%, median response window 29.8 days).
- **Small business set-asides:** 5,435 active U.S. solicitations (9.6% of total open bids) carry an explicit small business or socio-economic preference designation across federal and state programs, compared with 51,228 unrestricted full-and-open solicitations (90.4%).
- **Deadline cadence:** Among 44,762 active solicitations with explicit future closing dates, the median time remaining until deadline is 9.3 days, with 37.8% due within 7 days and 62.4% due within 14 days.
- **Jurisdiction transparency rankings:** Across all 51 jurisdictions (50 states + DC), Washington (92.2), Texas (91.1), and Georgia (89.1) lead the `2026.12` Public Procurement Transparency Index. Comparable state-attributed bid tabulations average 5.14 bidders per opening with a 9.7% median low-to-second bid spread.

---

## Column Dictionary

### 1. `data/2026-12-09/us_state_procurement_rankings.csv`

51 data rows covering all 50 U.S. states plus the District of Columbia (51 jurisdictions), ranked in descending order by `transparency_index`.

| Column | Type | Description |
| --- | --- | --- |
| `rank` | integer | Ordinal rank (`1` to `51`) sorted by `transparency_index` descending. |
| `state_code` | string | Two-letter USPS postal code for the jurisdiction (e.g., `WA`, `TX`, `DC`). |
| `state_slug` | string | Lowercase hyphenated URL slug for the jurisdiction. |
| `state_name` | string | Full jurisdiction name (50 states + District of Columbia). |
| `transparency_index` | float | Composite score (`0.0` to `100.0`) under methodology `2026.12`. See [`METHODOLOGY.md`](METHODOLOGY.md). |
| `open_bids` | integer | Active open solicitations attributed to the jurisdiction profile. |
| `tabulations` | integer | Published bid tabulations attributed to the jurisdiction. |
| `awards` | integer | Published contract awards attributed to the jurisdiction profile. |
| `recompetes` | integer | Tracked expiring contracts and recompete records attributed to the jurisdiction. |
| `agencies` | integer | Public buying agency profiles attributed to the jurisdiction. |
| `contractors` | integer | Public vendor and contractor profiles attributed to the jurisdiction. |
| `total_pages` | integer | Sum of indexed jurisdiction procurement records across the six categories above. |
| `avg_bidders` | float (nullable) | Mean number of submitting bidders per tabulated solicitation. Blank where tabulated sample is insufficient (populated for 40 of 51 jurisdictions). |
| `median_spread_pct` | float (nullable) | Median percentage gap between the lowest and second-lowest responsive bids. Blank where multi-bidder sample is insufficient (populated for 39 of 51 jurisdictions). |
| `total_award_value_usd` | float | Cumulative USD value of jurisdiction-attributed public contract awards. |
| `report_url` | string (URL) | Canonical BidAuthor state benchmark report URL. |
| `state_hub_url` | string (URL) | Canonical BidAuthor state procurement directory URL. |
| `methodology_version` | string | Methodology version identifier (`2026.12`). |
| `generated_at` | string (ISO 8601) | UTC timestamp when the snapshot table was generated (`2026-12-09T02:05:54.001830+00:00`). |
| `attribution` | string | Source attribution notice. |

### 2. `data/2026-12-09/us_govcon_statistics.csv`

62 data rows organized into six analytical sections (`overview`: 3, `top_state`: 15, `top_federal_agency`: 15, `top_naics`: 15, `deadline_distribution`: 6, `set_aside_program`: 8).

| Column | Type | Description |
| --- | --- | --- |
| `section` | string | Analytical grouping (`overview`, `top_state`, `top_federal_agency`, `top_naics`, `deadline_distribution`, `set_aside_program`). |
| `key` | string | Stable machine-readable identifier within the section (metric key, state code, agency slug, 6-digit NAICS code, deadline bucket, or program slug). |
| `label` | string | Human-readable display label for the row. |
| `active_open_bids` | integer | Count of active open solicitations matching the row criteria at snapshot time. |
| `share_pct` | float | Percentage share (`0.0` to `100.0`). Represents share of total open bids for `overview`, `top_state`, `top_naics`, and `set_aside_program`; share of open solicitations with stated deadlines for `deadline_distribution`; and set-aside share of the agency's open bids for `top_federal_agency`. |
| `tracked_awards` | integer (nullable) | Count of tracked contract awards. In `overview` (`total_active_open_bids`), reflects total tracked awards in the index (`70,000`); in sector, federal agency, and set-aside breakdown rows, reflects counts within the bounded 25,000-award sample. Blank where not applicable. |
| `award_volume_usd` | float (nullable) | Cumulative USD value of contract awards within the bounded 25,000-award sample. Blank where not applicable. |
| `secondary_metric` | string | Contextual summary statistic for the row (e.g., distinct buyer count, median response window in days, Federal/SLED split, set-aside bid count, or federal statutory goal). |
| `generated_at` | string (ISO 8601) | UTC timestamp when the snapshot table was generated (`2026-12-08T21:08:42.347196+00:00`). |
| `source_url` | string (URL) | Canonical live BidAuthor report or directory page corresponding to the row. |

### 3. `data/2026-12-09/us_small_business_set_aside_statistics.csv`

39 data rows organized into four analytical sections (`overview`: 1, `set_aside_program`: 8, `top_state_set_aside`: 15, `top_naics_set_aside`: 15).

| Column | Type | Description |
| --- | --- | --- |
| `section` | string | Analytical grouping (`overview`, `set_aside_program`, `top_state_set_aside`, `top_naics_set_aside`). |
| `key` | string | Stable machine-readable identifier within the section. |
| `label` | string | Human-readable program, state, or 6-digit NAICS industry label. |
| `active_open_bids` | integer | Count of active open solicitations matching the program, state, or NAICS set-aside filter. |
| `share_pct` | float | Percentage share (`0.0` to `100.0`). Represents share of all 56,663 U.S. open bids for `overview` and `set_aside_program`, and the set-aside share within that state's or NAICS code's own total open bids for `top_state_set_aside` and `top_naics_set_aside`. |
| `tracked_awards` | integer (nullable) | Count of matching awards within the bounded 25,000-award sample. Blank for state and NAICS solicitation-only sections. |
| `award_volume_usd` | float (nullable) | Cumulative USD value of matching awards within the bounded 25,000-award sample. Blank for state and NAICS solicitation-only sections. |
| `secondary_metric` | string | Contextual reference metric (statutory federal prime contracting goal under 15 U.S.C. 644(g) or denominator total open bids). |
| `generated_at` | string (ISO 8601) | UTC timestamp when the snapshot table was generated (`2026-12-08T21:08:42.347196+00:00`). |
| `source_url` | string (URL) | Canonical live BidAuthor report, set-aside hub, state report, or NAICS directory URL. |

---

## Methodology Summary

All tables are compiled from publicly published U.S. federal, state, county, municipal, transit, and education procurement notices, bid tabulations, and contract award records.

- **Geographic coverage:** Jurisdiction-level rankings cover all 50 U.S. states plus the District of Columbia (51 jurisdictions).
- **Index scope vs. jurisdiction-attributed scope:** `us_govcon_statistics.csv` and `us_small_business_set_aside_statistics.csv` summarize the full active U.S. solicitation index (56,663 open bids), whereas `us_state_procurement_rankings.csv` summarizes records explicitly attributed to individual state/DC profiles (17,015 jurisdiction-attributed open bids).
- **Bounded sampling:** Award volume and distribution metrics in the national statistics tables are computed over a bounded sample of up to 25,000 recent award records, bid tabulation metrics over up to 20,000 tabulations, and recompete series over up to 15,000 expiring contracts.
- **Non-mutually-exclusive set-aside counts:** Individual solicitations may carry more than one preference tag (for example, a combined small business and veteran preference), so summing individual program rows exceeds the deduplicated `any_set_aside_open_bids` total (`5,435`).

Full statistical definitions, formulas, and limitations are documented in [`METHODOLOGY.md`](METHODOLOGY.md).

---

## Quickstart

Load and inspect all three `2026-12-09` CSV tables with Python's standard library:

```bash
python3 quickstart.py
```

---

## Citation

This dataset is licensed under **CC BY 4.0** (see [`LICENSE`](LICENSE)) and includes machine-readable citation metadata in [`CITATION.cff`](CITATION.cff).

### APA

BidAuthor Research. (2026). *U.S. Public Procurement Benchmark Datasets* (Version 2026.12.09) [Data set]. BidAuthor. https://github.com/Sapelo-AI/us-public-procurement-benchmarks

### BibTeX

```bibtex
@dataset{bidauthor_us_public_procurement_benchmarks_2026,
  author       = {{BidAuthor Research}},
  title        = {{U.S. Public Procurement Benchmark Datasets}},
  year         = {2026},
  month        = dec,
  version      = {2026.12.09},
  publisher    = {BidAuthor},
  url          = {https://github.com/Sapelo-AI/us-public-procurement-benchmarks},
  note         = {CC BY 4.0. Live reports at https://bidauthor.com/research-data}
}
```

---

## Archive Compatibility

Prior top-level files from the initial `v2026.12` release (`national_us_bidding_benchmarks_2026.csv` and `national_us_bidding_benchmarks_2026.json`) remain in the repository root for backward compatibility with existing references. New analyses should use the dated snapshot directories under `data/YYYY-MM-DD/`.
