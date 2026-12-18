"""Reconcile reported sums from released aggregates only."""
import csv
from pathlib import Path

with (Path(__file__).parent / "annual.csv").open() as source:
    rows = list(csv.DictReader(source))
assert [int(r["year"]) for r in rows] == list(range(2016, 2027))
for key, total, excluded in [("baseline_R", 28.92, 3.37), ("cycle_R", 34.01, 15.47)]:
    result = sum(float(r[key]) for r in rows)
    other = sum(float(r[key]) for r in rows if r["year"] != "2022")
    assert (round(result, 2), round(other, 2)) == (total, excluded)
    print(f"{key:12}  All years {result:+.2f}   Excluding 2022 {other:+.2f}")
