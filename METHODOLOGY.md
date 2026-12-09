# Methodology

This document describes the data sources, definitions, scoring formulas, bounded sample parameters, and limitations for the `2026-12-09` release (`v2026.12.09`, methodology `2026.12`) of the **U.S. Public Procurement Benchmark Datasets** published by BidAuthor.

## 1. Data Sources and Scope

All summary tables in this repository are derived strictly from publicly published U.S. government procurement records, including:

- Federal solicitation notices, amendments, set-aside classifications, and contract awards published on SAM.gov and federal procurement feeds.
- State, county, municipal, transit, and public education (SLED) solicitation notices, public bid tabulations, and contract award records published on official government procurement portals.

No private submissions, non-public commercial datasets, vendor contact lists, or personally identifiable records are included in these tables. Every published file contains aggregated counts, medians, means, shares, or jurisdiction-level summary scores.

## 2. Snapshot Timing and Version Freezing

The live interactive reports on `bidauthor.com` refresh continuously as government portals publish new solicitations and awards. To support reproducible academic, policy, and journalistic research, this repository freezes point-in-time CSV snapshots under `data/YYYY-MM-DD/`:

- `data/2026-12-09/us_state_procurement_rankings.csv`: generated `2026-12-09T02:05:54.001830+00:00`.
- `data/2026-12-09/us_govcon_statistics.csv`: generated `2026-12-08T21:08:42.347196+00:00`.
- `data/2026-12-09/us_small_business_set_aside_statistics.csv`: generated `2026-12-08T21:08:42.347196+00:00`.

Live, continuously refreshed equivalents are maintained at:

- https://bidauthor.com/reports/state-procurement-rankings
- https://bidauthor.com/reports/government-contracting-statistics
- https://bidauthor.com/reports/small-business-govcon-statistics
- https://bidauthor.com/research-data

## 3. Jurisdiction Coverage and Scope Reconciliation

The state rankings table covers **all 50 U.S. states plus the District of Columbia (51 jurisdictions)**.

Researchers comparing totals across tables should note an intentional scope difference between the national statistics tables and the jurisdiction rankings table:

- **Full active U.S. solicitation index (`us_govcon_statistics.csv`, `us_small_business_set_aside_statistics.csv`):** Aggregates all 56,663 active federal and SLED open solicitations across 13,003 buying agencies, including nationwide, multi-state, and federal notices without a single state place-of-performance profile.
- **Jurisdiction-attributed profile index (`us_state_procurement_rankings.csv`):** Aggregates only records explicitly attributed to an individual state or DC procurement profile (17,015 open bids, 15,109 bid tabulations, 1,522 awards, 17,105 recompetes, 694 agencies, and 19,464 contractors across the 51 jurisdictions).

Because national or multi-state federal notices are not assigned to a single state profile in the rankings table, the sum of `open_bids` across the 51 jurisdictions (`17,015`) is smaller than the national index total (`56,663`).

## 4. BidAuthor Public Procurement Transparency Index (`2026.12`)

In `us_state_procurement_rankings.csv`, each of the 51 jurisdictions receives a deterministic `transparency_index` score on a `0.0` to `100.0` scale composed of three weighted pillars:

1. **Published Bid Tabulations Ratio and Depth (45 points):** Measures the availability and volume of publicly released line-item or total bid tabulations relative to procurement activity in the jurisdiction.
2. **Active Open Bid and Contract Lifecycle Publication (30 points):** Measures public visibility across active solicitations, published contract awards, and expiring recompete records.
3. **Public Agency and Contractor Profile Coverage (25 points):** Measures the breadth of identifiable public buying agencies and participating vendor records disclosed in public procurement feeds.

Higher scores reflect greater public disclosure and machine-readable availability of bidding outcomes rather than total state economic size.

## 5. Bidding Competition Metrics

Where publicly released bid tabulations are available:

- **`avg_bidders`:** Arithmetic mean number of responsive firms submitting priced bids per tabulated solicitation.
- **`median_spread_pct`:** Median percentage difference between the lowest responsive bid ($B_1$) and the second-lowest responsive bid ($B_2$), defined for multi-bidder tabulations with $B_1 > 0$ as:

  $$\text{Spread (\%)} = \frac{B_2 - B_1}{B_1} \times 100$$

Jurisdictions lacking sufficient comparable tabulations are left blank (`""`) rather than imputed. In the `2026-12-09` snapshot, `avg_bidders` is reported for 40 of 51 jurisdictions and `median_spread_pct` is reported for 39 of 51 jurisdictions.

## 6. Bounded Sampling Disclosures

To keep live public reporting deterministic and computationally bounded, selected distribution and award metrics in `us_govcon_statistics.csv` and `us_small_business_set_aside_statistics.csv` are evaluated over fixed upper-bound samples rather than unbounded historical archives:

- **Contract award metrics (`tracked_awards`, `award_volume_usd`):** While the index tracks `70,000` published contract awards overall, sector, federal agency, and set-aside award counts and USD volumes are computed from a bounded sample of up to `25,000` recent award records (`award_pool_limit = 25,000`). In the `2026-12-09` snapshot, this 25,000-award sample spans `9,658` federal awards ($67.66B) and `15,342` SLED awards ($934.41B, including multi-year blanket and IDIQ contract ceilings).
- **Bid tabulation distributions:** Evaluated over a bounded sample of up to `20,000` recent public bid tabulations (`result_pool_limit = 20,000`).
- **Expiring recompete series:** Evaluated over a bounded sample of up to `15,000` upcoming contract expirations (`recompete_pool_limit = 15,000`).
- **Deadline and response-window distributions:** `deadline_distribution` in `us_govcon_statistics.csv` covers the `44,762` active open solicitations carrying an explicit future closing timestamp (`share_pct` sums to 100.0% across the six buckets). Median response window calculations (`13.0` days federal, `29.8` days SLED, `26.0` days overall) cover the `36,085` active solicitations with both valid posting and closing dates.

## 7. Small Business Set-Aside Classification and Statutory Benchmarks

In `us_small_business_set_aside_statistics.csv` and the `set_aside_program` section of `us_govcon_statistics.csv`:

- Solicitations are classified using official set-aside codes and preference metadata published by federal and state portals (Total Small Business, SBA 8(a), SDVOSB, WOSB/EDWOSB, HUBZone, Veteran-Owned / State Veteran Preference, and DBE/MBE/WBE Disadvantaged Business Preference).
- **Non-mutually-exclusive categories:** Because a single solicitation can carry multiple overlapping preference tags, the sum of individual set-aside program rows exceeds the deduplicated `any_set_aside_open_bids` total (`5,435`, or `9.6%` of `56,663` active open solicitations).
- **Difference from annual SBA Scorecards:** Statutory federal prime contracting goals referenced in `secondary_metric` (23% Small Business, 5% SDB/8(a), 5% SDVOSB, 5% WOSB, 3% HUBZone under 15 U.S.C. 644(g)) apply to annual federal prime contract dollars after federal goaling exclusions. These tables report point-in-time solicitation counts and bounded award samples across both federal and SLED markets and should not be interpreted as official SBA fiscal-year scorecard tallies.

## 8. Known Limitations

- **Portal coverage variation:** Public agencies publish procurement records with uneven granularity. Some states release complete line-item bid tabulations online while others publish only solicitation notices or PDF attachments without structured award prices.
- **Multi-year contract ceilings:** SLED and federal award values reported by issuing portals can reflect maximum contract ceilings, indefinite-delivery/indefinite-quantity (IDIQ) estimates, or multi-year cooperative purchasing caps rather than single-year obligated spend.
- **Source agency naming:** In `us_govcon_statistics.csv` (`top_federal_agency`), agency labels reflect normalized display strings from official federal solicitation feeds; distinct source strings referring to the same parent organization (for example, `National Science Foundation` and `U.S. National Science Foundation`) are preserved as reported in the underlying snapshot rather than merged post hoc.
- **NAICS label completeness:** Solicitations that report a valid 6-digit NAICS code without an accompanying industry title in the source feed are labeled generically as `NAICS <code_number>` while preserving the exact 6-digit code in `key`.
