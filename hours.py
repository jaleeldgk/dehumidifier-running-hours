"""Work out the running hours behind each ENERGY STAR dehumidifier's yearly kWh figure.

Downloads the public list and writes dehumidifier-hours.csv. Needs Python 3.9+, nothing to install.
"""
import csv, json, statistics, urllib.request

URL = "https://data.energystar.gov/resource/mgiu-hu4z.json?$limit=5000"
LITERS_PER_PINT = 0.473
TEST_HOURS = 1095  # 10 CFR 430, Appendix X1

with urllib.request.urlopen(URL, timeout=60) as r:
    models = json.load(r)

rows = []
for m in models:
    pints = float(m["dehumidifier_water_removal_capacity_per_appendix_x1_pints_day"])
    ief = float(m["dehumidifier_efficiency_integrated_energy_factor_l_kwh_"])
    kwh = float(m["annual_energy_consumption_kwh_yr"])
    kw = pints * LITERS_PER_PINT / ief / 24
    rows.append([m["pd_id"], m["brand_name"], m["model_number"], m["dehumidifier_type"],
                 pints, ief, kwh, round(kw, 3), round(kwh / kw)])
rows.sort(key=lambda r: (r[1].lower(), r[2], r[0]))

with open("dehumidifier-hours.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["energy_star_id", "brand", "model", "type", "pints_per_day", "liters_per_kwh",
                "listed_kwh_per_year", "running_kw", "implied_hours_per_year"])
    w.writerows(rows)

hours = [r[-1] for r in rows]
near = sum(abs(h / TEST_HOURS - 1) <= 0.10 for h in hours)
print(f"{len(rows)} listings, median {statistics.median(hours):.0f} hours, {near} within 10% of {TEST_HOURS}")
