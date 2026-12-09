"""Quickstart loader for the 2026-12-09 U.S. Public Procurement Benchmark Datasets."""
import csv
from pathlib import Path

SNAPSHOT_DIR = Path(__file__).parent / "data" / "2026-12-09"
TABLES = [
    "us_state_procurement_rankings.csv",
    "us_govcon_statistics.csv",
    "us_small_business_set_aside_statistics.csv",
]

for filename in TABLES:
    csv_path = SNAPSHOT_DIR / filename
    with csv_path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print(f"=== {filename} ({len(rows)} rows) ===")
    for row in rows[:3]:
        print(" ", row)
