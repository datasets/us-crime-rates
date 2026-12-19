"""Build data/*.csv from the FBI Crime Data Explorer downloads in archive/."""
import csv, glob, json, os
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")
m = defaultdict(dict)
for path in sorted(glob.glob(os.path.join(A, "cde-*.json"))):
    kind = {"V": "violent", "P": "property"}[os.path.basename(path).split("-")[1]]
    d = json.load(open(path))
    for key, v in d["offenses"]["actuals"]["United States Offenses"].items():
        mm, yy = key.split("-")
        rec = m[f"{yy}-{mm}"]
        rec[f"{kind}_offenses"] = v
        rec[f"{kind}_rate"] = d["offenses"]["rates"]["United States Offenses"][key]
        rec["population"] = d["populations"]["population"]["United States"][key]
        rec["covered_population"] = d["populations"]["participated_population"]["United States"][key]
        rec["coverage_pct"] = d["tooltips"]["Percent of Population Coverage"]["United States"][key]
months = sorted(k for k, v in m.items() if v.get("violent_offenses") is not None and v.get("property_offenses") is not None)
# Agencies report late, so the latest months are incomplete: flag months in the last
# year with less than 95% coverage, and only count a year once every month has at
# least 70% coverage (2021, the switch to NIBRS, sits at 74-80%).
PROVISIONAL_BELOW, YEAR_MIN_COVERAGE = 95, 70
recent = set(months[-12:])
cols = ["violent_offenses", "violent_rate", "property_offenses", "property_rate", "population", "covered_population", "coverage_pct"]
with open(os.path.join(D, "monthly.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["month"] + cols + ["provisional"])
    for k in months:
        prov = k in recent and m[k]["coverage_pct"] < PROVISIONAL_BELOW
        w.writerow([f"{k}-01"] + [m[k][c] for c in cols] + ["true" if prov else "false"])
# yearly rate: the sum of the twelve monthly rates per 100,000 covered people
years = defaultdict(list)
for k in months:
    years[int(k[:4])].append(m[k])
with open(os.path.join(D, "annual.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "violent_rate", "property_rate", "violent_offenses", "property_offenses", "average_coverage_pct"])
    last_year = int(months[-1][:4])
    for y, recs in sorted(years.items()):
        if len(recs) < 12 or y >= last_year or min(r["coverage_pct"] for r in recs) < YEAR_MIN_COVERAGE:
            continue
        w.writerow([y, f"{sum(r['violent_rate'] for r in recs):.1f}", f"{sum(r['property_rate'] for r in recs):.1f}",
                    sum(r["violent_offenses"] for r in recs), sum(r["property_offenses"] for r in recs), f"{sum(r['coverage_pct'] for r in recs) / 12:.1f}"])
print(len(months), months[0], months[-1])
