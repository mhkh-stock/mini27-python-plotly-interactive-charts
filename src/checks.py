"""Checks as code — Mini #27.

Recomputes EVERY headline number from the raw CSVs with the
standard library only (no pandas, no plotly) and compares against
every output file: the 10 HTML charts, summary.json, the README and
findings.md. Also verifies the generator is deterministic and that
the monthly totals reconcile EXACTLY with Mini #12 (same shop,
same 24 months).

Run:  python3 src/checks.py
Exit code 0 = all checks pass. The count printed at the end is the
number the README quotes — this script parses the README's own
"NNN passing" line and asserts it equals the count it just ran,
so the README claim is reproducible, not typed from memory.
"""

import csv
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "raw"
OUT = ROOT / "outputs"
SRC = ROOT / "src"

# Monthly revenue, PKR — the Mini #12 values this pack must reconcile
# with, to the rupee. Copied from mini12's monthly_stats_SAMPLE.csv.
EXPECTED_MONTHLY = {
    "2024-01": 5029600, "2024-02": 6580100, "2024-03": 4844800,
    "2024-04": 5365700, "2024-05": 3784000, "2024-06": 4790000,
    "2024-07": 5964400, "2024-08": 5987300, "2024-09": 5430000,
    "2024-10": 6448100, "2024-11": 4564000, "2024-12": 4200700,
    "2025-01": 6123600, "2025-02": 4126200, "2025-03": 5090700,
    "2025-04": 6837700, "2025-05": 4750100, "2025-06": 4307300,
    "2025-07": 5734100, "2025-08": 5204300, "2025-09": 4837600,
    "2025-10": 5265300, "2025-11": 4926900, "2025-12": 4625100,
}
EXPECTED_AD_SPEND = {
    "2024-01": 259000, "2024-02": 381000, "2024-03": 276000,
    "2024-04": 303000, "2024-05": 218000, "2024-06": 292000,
    "2024-07": 313000, "2024-08": 375000, "2024-09": 368000,
    "2024-10": 408000, "2024-11": 225000, "2024-12": 204000,
    "2025-01": 314000, "2025-02": 262000, "2025-03": 310000,
    "2025-04": 445000, "2025-05": 259000, "2025-06": 187000,
    "2025-07": 284000, "2025-08": 221000, "2025-09": 255000,
    "2025-10": 326000, "2025-11": 299000, "2025-12": 250000,
}
GRAND_TOTAL = 124817600
AD_TOTAL = 7034000
CATEGORIES = ["Mobiles", "Laptops", "TVs", "Home Appliances", "Accessories"]
CHANNELS = ["In-Store", "Online", "WhatsApp"]
CITIES = ["Lahore", "Karachi", "Islamabad", "Rawalpindi", "Faisalabad"]
CHARTS = [
    "chart_01_monthly_line_rangeslider.html",
    "chart_02_grouped_bar_dropdown.html",
    "chart_03_stacked_area.html",
    "chart_04_scatter_adspend_trendline.html",
    "chart_05_sunburst_category_product.html",
    "chart_06_heatmap_month_category.html",
    "chart_07_boxplot_channel.html",
    "chart_08_dual_axis_line_bar.html",
    "chart_09_animated_bar_race.html",
    "chart_10_dashboard_combo.html",
]

COUNT = 0
FAILURES = []


def check(cond, label):
    global COUNT
    COUNT += 1
    if not cond:
        FAILURES.append(label)
        print(f"  FAIL: {label}")


def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def main():
    # ---- 1. project files exist -------------------------------------
    for rel in ["README.md", "requirements.txt", ".gitignore", "LICENSE",
                "data/README.md", "src/generate_data.py",
                "src/build_charts.py", "src/checks.py",
                "outputs/summary.json", "outputs/findings.md"]:
        check((ROOT / rel).is_file(), f"exists: {rel}")
    lic = (ROOT / "LICENSE").read_bytes()
    check(len(lic) == 270, "LICENSE is 270 bytes (canonical text)")
    check(lic.startswith(b"Copyright (c) 2026 Muhammad Hashir"),
          "LICENSE starts with the copyright line")
    canonical = Path.home() / "workspace" / "your_files" / \
        "LICENSE-all-rights-reserved.txt"
    if canonical.is_file():
        check(lic == canonical.read_bytes(),
              "LICENSE byte-identical to the canonical text")
    req = (ROOT / "requirements.txt").read_text()
    check("plotly==5.24.1" in req, "requirements pins plotly==5.24.1")
    check("pandas==2.2.3" in req, "requirements pins pandas==2.2.3")
    check("numpy==1.26.4" in req, "requirements pins numpy==1.26.4")
    check("matplotlib==3.6.3" not in req, "no broken matplotlib==3.6.3 pin")
    check("matplotlib" not in req, "matplotlib not needed, not pinned")
    gi = (ROOT / ".gitignore").read_text()
    check("*.db" in gi, ".gitignore excludes *.db")
    check("__pycache__" in gi, ".gitignore excludes __pycache__")

    # ---- 2. raw CSVs: shape, schema, no bad rows --------------------
    sales = read_csv(DATA / "sales_monthly_SAMPLE.csv")
    cities = read_csv(DATA / "monthly_city_SAMPLE.csv")
    ad = read_csv(DATA / "monthly_ad_spend_SAMPLE.csv")
    check(len(sales) == 864, f"sales rows = 864 (got {len(sales)})")
    check(len(cities) == 120, f"city rows = 120 (got {len(cities)})")
    check(len(ad) == 24, f"ad-spend rows = 24 (got {len(ad)})")
    check(list(sales[0].keys()) == ["month", "category", "product",
                                    "channel", "units", "revenue_pkr"],
          "sales CSV columns")
    check(list(cities[0].keys()) == ["month", "city", "revenue_pkr"],
          "city CSV columns")
    check(list(ad[0].keys()) == ["month", "ad_spend_pkr"],
          "ad-spend CSV columns")
    months = sorted({r["month"] for r in sales})
    check(months == sorted(EXPECTED_MONTHLY),
          "sales months are exactly 2024-01..2025-12, consecutive")
    check({r["category"] for r in sales} == set(CATEGORIES),
          "sales categories are the 5 expected")
    check({r["channel"] for r in sales} == set(CHANNELS),
          "sales channels are the 3 expected")
    check({r["city"] for r in cities} == set(CITIES),
          "city file has the 5 expected cities")
    check(len({r["product"] for r in sales}) == 12,
          "sales file has 12 products")
    for r in sales:
        rev, units = int(r["revenue_pkr"]), int(r["units"])
        if rev <= 0 or units <= 0:
            check(False, f"non-positive row: {r}")
            break
    else:
        check(True, "every sales row has positive revenue and units")
    check(all(int(r["revenue_pkr"]) % 100 == 0 for r in sales),
          "every sales revenue is a whole PKR 100 (allocation unit)")
    check(all(int(r["revenue_pkr"]) % 100 == 0 for r in cities),
          "every city revenue is a whole PKR 100")

    # ---- 3. reconciliation with Mini #12 ----------------------------
    monthly = {}
    for r in sales:
        monthly[r["month"]] = monthly.get(r["month"], 0) + int(r["revenue_pkr"])
    for m, expected in EXPECTED_MONTHLY.items():
        check(monthly.get(m) == expected,
              f"month {m} sums to Mini #12 value PKR {expected:,}")
    grand = sum(monthly.values())
    check(grand == GRAND_TOTAL,
          f"grand total PKR {GRAND_TOTAL:,} (got {grand:,})")
    city_monthly = {}
    for r in cities:
        city_monthly[r["month"]] = city_monthly.get(r["month"], 0) + \
            int(r["revenue_pkr"])
    for m, expected in EXPECTED_MONTHLY.items():
        check(city_monthly.get(m) == expected,
              f"city file month {m} also sums to PKR {expected:,}")
    ad_monthly = {r["month"]: int(r["ad_spend_pkr"]) for r in ad}
    for m, expected in EXPECTED_AD_SPEND.items():
        check(ad_monthly.get(m) == expected,
              f"ad spend {m} matches Mini #12 PKR {expected:,}")
    check(sum(ad_monthly.values()) == AD_TOTAL,
          f"total ad spend PKR {AD_TOTAL:,}")

    # ---- 4. shares sum to 100% ---------------------------------------
    cat_tot = {}
    for r in sales:
        cat_tot[r["category"]] = cat_tot.get(r["category"], 0) + \
            int(r["revenue_pkr"])
    check(abs(sum(cat_tot.values()) - grand) == 0,
          "category totals sum to the grand total")
    check(abs(sum(100 * v / grand for v in cat_tot.values()) - 100) < 0.01,
          "category shares sum to 100%")
    chan_tot = {}
    for r in sales:
        chan_tot[r["channel"]] = chan_tot.get(r["channel"], 0) + \
            int(r["revenue_pkr"])
    check(abs(sum(100 * v / grand for v in chan_tot.values()) - 100) < 0.01,
          "channel shares sum to 100%")
    city_tot = {}
    for r in cities:
        city_tot[r["city"]] = city_tot.get(r["city"], 0) + \
            int(r["revenue_pkr"])
    check(abs(sum(100 * v / grand for v in city_tot.values()) - 100) < 0.01,
          "city shares sum to 100%")
    prod_tot = {}
    for r in sales:
        prod_tot[r["product"]] = prod_tot.get(r["product"], 0) + \
            int(r["revenue_pkr"])
    check(abs(sum(prod_tot.values()) - grand) == 0,
          "product totals sum to the grand total")
    top_cat = max(cat_tot, key=cat_tot.get)
    top_chan = max(chan_tot, key=chan_tot.get)
    top_city = max(city_tot, key=city_tot.get)
    top_prod = max(prod_tot, key=prod_tot.get)
    check(top_cat == "Mobiles", f"top category is Mobiles (got {top_cat})")
    check(top_chan == "In-Store", f"top channel is In-Store (got {top_chan})")
    check(top_city == "Lahore", f"top city is Lahore (got {top_city})")
    check(top_prod == "Smartphones",
          f"top product is Smartphones (got {top_prod})")

    # ---- 5. summary.json recomputed from scratch --------------------
    summary = json.loads((OUT / "summary.json").read_text())
    check(summary["grand_total_revenue_pkr"] == grand, "summary grand total")
    check(summary["total_ad_spend_pkr"] == AD_TOTAL, "summary ad spend")
    check(summary["months"] == 24, "summary months = 24")
    check(summary["average_month_revenue_pkr"] == round(grand / 24, 2),
          "summary average month")
    peak_m = max(monthly, key=monthly.get)
    worst_m = min(monthly, key=monthly.get)
    check(summary["peak_month"] == peak_m, "summary peak month")
    check(summary["peak_month_revenue_pkr"] == monthly[peak_m],
          "summary peak month value")
    check(summary["worst_month"] == worst_m, "summary worst month")
    check(summary["worst_month_revenue_pkr"] == monthly[worst_m],
          "summary worst month value")
    check(summary["total_units"] == sum(int(r["units"]) for r in sales),
          "summary total units")
    check(summary["top_category"] == top_cat, "summary top category")
    check(summary["top_category_revenue_pkr"] == cat_tot[top_cat],
          "summary top category value")
    check(summary["top_channel"] == top_chan, "summary top channel")
    check(summary["top_channel_revenue_pkr"] == chan_tot[top_chan],
          "summary top channel value")
    check(summary["top_city"] == top_city, "summary top city")
    check(summary["top_city_revenue_pkr"] == city_tot[top_city],
          "summary top city value")
    check(summary["top_product"] == top_prod, "summary top product")
    check(summary["top_product_revenue_pkr"] == prod_tot[top_prod],
          "summary top product value")
    rev24 = sum(v for m, v in monthly.items() if m.startswith("2024"))
    rev25 = sum(v for m, v in monthly.items() if m.startswith("2025"))
    check(summary["revenue_2024_pkr"] == rev24, "summary 2024 revenue")
    check(summary["revenue_2025_pkr"] == rev25, "summary 2025 revenue")
    # OLS r / R^2 recomputed with plain arithmetic (no numpy).
    xs = [ad_monthly[m] for m in sorted(ad_monthly)]
    ys = [monthly[m] for m in sorted(monthly)]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    r = sxy / math.sqrt(sxx * syy)
    slope, intercept = sxy / sxx, my - (sxy / sxx) * mx
    ss_res = sum((y - (slope * x + intercept)) ** 2 for x, y in zip(xs, ys))
    r2 = 1 - ss_res / syy
    check(abs(summary["ad_spend_revenue_correlation_r"] - round(r, 4)) < 1e-9,
          "summary ad-spend correlation r")
    check(abs(summary["ad_spend_revenue_ols_r_squared"] - round(r2, 4)) < 1e-9,
          "summary OLS R^2")

    # ---- 6. HTML charts: exist, non-trivial, carry their data -------
    htmls = {}
    for name in CHARTS:
        p = OUT / name
        check(p.is_file(), f"exists: outputs/{name}")
        size = p.stat().st_size if p.is_file() else 0
        check(size > 1_000_000,
              f"{name} is self-contained (>1 MB embedded Plotly.js, got {size:,})")
        text = p.read_text(errors="replace") if p.is_file() else ""
        htmls[name] = text
        check("plotly" in text.lower(), f"{name} contains Plotly library")
        check("</html>" in text, f"{name} is a complete HTML document")
        check("SAMPLE" in text, f"{name} carries the SAMPLE footer")
    # each chart contains at least one value it was built from
    check(str(monthly["2024-01"]) in htmls[CHARTS[0]],
          "chart 01 contains Jan 2024 monthly revenue")
    check(str(monthly["2025-04"]) in htmls[CHARTS[0]],
          "chart 01 contains peak month revenue")
    mob_2024_01 = sum(int(r["revenue_pkr"]) for r in sales
                      if r["month"] == "2024-01" and r["category"] == "Mobiles")
    check(str(mob_2024_01) in htmls[CHARTS[1]],
          "chart 02 contains Mobiles Jan 2024 revenue")
    check(str(mob_2024_01) in htmls[CHARTS[2]],
          "chart 03 contains Mobiles Jan 2024 revenue")
    check("dropdown" in htmls[CHARTS[1]].lower()
          or "updatemenus" in htmls[CHARTS[1]],
          "chart 02 contains the dropdown control")
    check("rangeslider" in htmls[CHARTS[0]],
          "chart 01 contains the range slider")
    check(str(ad_monthly["2024-01"]) in htmls[CHARTS[3]],
          "chart 04 contains Jan 2024 ad spend")
    check(str(monthly["2024-01"]) in htmls[CHARTS[3]],
          "chart 04 contains Jan 2024 revenue")
    check(str(cat_tot["Mobiles"]) in htmls[CHARTS[4]],
          "chart 05 contains Mobiles total")
    check(str(prod_tot["Smartphones"]) in htmls[CHARTS[4]],
          "chart 05 contains Smartphones total")
    check(str(mob_2024_01) in htmls[CHARTS[5]],
          "chart 06 heatmap contains Mobiles Jan 2024 cell")
    in_store_2024_01 = sum(int(r["revenue_pkr"]) for r in sales
                           if r["month"] == "2024-01"
                           and r["channel"] == "In-Store")
    check(str(in_store_2024_01) in htmls[CHARTS[6]],
          "chart 07 contains In-Store Jan 2024 revenue")
    check(str(sum(int(r["units"]) for r in sales
                if r["month"] == "2024-01")) in htmls[CHARTS[7]],
          "chart 08 contains Jan 2024 unit count")
    check("frames" in htmls[CHARTS[8]],
          "chart 09 contains animation frames")
    check(str(cat_tot["Laptops"]) in htmls[CHARTS[9]],
          "chart 10 contains Laptops total")
    check(str(city_tot["Lahore"]) in htmls[CHARTS[9]],
          "chart 10 contains Lahore total")
    check(str(chan_tot["Online"]) in htmls[CHARTS[9]],
          "chart 10 contains Online total")

    # ---- 7. README + findings quote the computed numbers ------------
    readme = (ROOT / "README.md").read_text()
    findings = (OUT / "findings.md").read_text()
    check("124,817,600" in readme, "README states the grand total")
    check("Mobiles" in readme and "47,304,100" in readme,
          "README states top category + value")
    check("In-Store" in readme and "64,910,900" in readme,
          "README states top channel + value")
    check("Lahore" in readme and "42,833,600" in readme,
          "README states top city + value")
    check("124,817,600" in findings, "findings.md states the grand total")
    check("Mobiles" in findings, "findings.md names the top category")
    check("0.8624" in readme or "0.86" in readme,
          "README states the ad-spend correlation")

    # ---- 8. generator determinism ------------------------------------
    with tempfile.TemporaryDirectory(dir=ROOT) as td:
        td = Path(td)
        proc = subprocess.run(
            [sys.executable, str(SRC / "generate_data.py"),
             "--out-dir", str(td)], capture_output=True, text=True)
        check(proc.returncode == 0, "generate_data.py re-runs cleanly")
        for fname in ("sales_monthly_SAMPLE.csv", "monthly_city_SAMPLE.csv",
                      "monthly_ad_spend_SAMPLE.csv"):
            check((td / fname).read_bytes() == (DATA / fname).read_bytes(),
                  f"determinism: {fname} byte-identical on re-run")

    # ---- 9. README check-count claim is reproducible -----------------
    # The claim must equal the FINAL count, which is the running
    # total at this point plus this very check (the last one).
    m = re.search(r"(\d[\d,]*)\s+passing", readme)
    check(m is not None, "README carries a 'NNN passing' check count")
    if m:
        claimed = int(m.group(1).replace(",", ""))
        check(claimed == COUNT + 1,
              f"README check count {claimed} == checks actually run ({COUNT + 1})")

    print(f"\n{COUNT} checks, {len(FAILURES)} failures")
    if FAILURES:
        print("FAILURES:")
        for f in FAILURES:
            print(f"  - {f}")
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
