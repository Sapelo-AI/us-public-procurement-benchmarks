"""Quickstart analysis for the 2026 US Public Procurement Benchmark Dataset."""
import csv
from pathlib import Path

csv_path = Path(__file__).parent / "national_us_bidding_benchmarks_2026.csv"
with csv_path.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print(f"Loaded {len(rows)} rows from {csv_path.name}")
for r in rows[:10]:
    print(r)
