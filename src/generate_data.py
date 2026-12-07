"""Regenerate the SAMPLE data files — Mini #27 sample data.

Fictional shop "Noor Electronics" (Lahore), 24 months Jan 2024–Dec 2025.
SAMPLE / DEMO data only — never real client or real business data.

Seeded (seed 27) and fully deterministic: re-running this script
reproduces every file byte-for-byte (src/checks.py verifies that).

Reconciliation with the rest of the library (deliberate, not a
coincidence): the monthly revenue totals are copied EXACTLY from
Mini #12 (monthly_stats_SAMPLE.csv, seed 131) — the same shop, the
same 24 months — so Mini #12, #13, #16, #19, #21, #22 and this pack
all agree on the headline number:

    Grand total revenue  PKR 124,817,600  (24 months)
    Total ad spend       PKR   7,034,000  (same 24 months)

Each month's revenue is then split across categories, products and
channels by weighted shares with a small monthly jitter, and across
cities in a second file. The split uses largest-remainder allocation
in PKR 100 units, so every monthly total — and therefore the grand
total — is exact to the rupee. Units are revenue / fixed product
price, rounded (see data/README.md for the honest quirk this
creates: units x price is close to, but not exactly, revenue).

Files written:
  data/raw/sales_monthly_SAMPLE.csv
      month, category, product, channel, units, revenue_pkr
      24 months x 12 products x 3 channels = 864 rows
  data/raw/monthly_city_SAMPLE.csv
      month, city, revenue_pkr
      24 months x 5 cities = 120 rows
  data/raw/monthly_ad_spend_SAMPLE.csv
      month, ad_spend_pkr
      24 rows, identical to Mini #12's ad-spend column
"""

import argparse
import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SEED = 27
MONTHS = [f"{y}-{m:02d}" for y in (2024, 2025) for m in range(1, 13)]

# Monthly revenue, PKR — copied EXACTLY from Mini #12
# (data/raw/monthly_stats_SAMPLE.csv, seed 131). Do not edit: the
# whole library reconciles on these 24 numbers.
MONTHLY_REVENUE = {
    "2024-01": 5029600, "2024-02": 6580100, "2024-03": 4844800,
    "2024-04": 5365700, "2024-05": 3784000, "2024-06": 4790000,
    "2024-07": 5964400, "2024-08": 5987300, "2024-09": 5430000,
    "2024-10": 6448100, "2024-11": 4564000, "2024-12": 4200700,
    "2025-01": 6123600, "2025-02": 4126200, "2025-03": 5090700,
    "2025-04": 6837700, "2025-05": 4750100, "2025-06": 4307300,
    "2025-07": 5734100, "2025-08": 5204300, "2025-09": 4837600,
    "2025-10": 5265300, "2025-11": 4926900, "2025-12": 4625100,
}
# Monthly ad spend, PKR — also copied exactly from Mini #12.
MONTHLY_AD_SPEND = {
    "2024-01": 259000, "2024-02": 381000, "2024-03": 276000,
    "2024-04": 303000, "2024-05": 218000, "2024-06": 292000,
    "2024-07": 313000, "2024-08": 375000, "2024-09": 368000,
    "2024-10": 408000, "2024-11": 225000, "2024-12": 204000,
    "2025-01": 314000, "2025-02": 262000, "2025-03": 310000,
    "2025-04": 445000, "2025-05": 259000, "2025-06": 187000,
    "2025-07": 284000, "2025-08": 221000, "2025-09": 255000,
    "2025-10": 326000, "2025-11": 299000, "2025-12": 250000,
}

# Base category shares of revenue (jittered +/- ~8% each month).
CATEGORY_SHARES = {
    "Mobiles": 0.38, "Laptops": 0.22, "TVs": 0.16,
    "Home Appliances": 0.14, "Accessories": 0.10,
}
# Product shares WITHIN their category (fixed — the mix is stable,
# the category totals move). Shares sum to 1.00 per category.
PRODUCTS = {
    "Mobiles": [("Smartphones", 0.82), ("Feature Phones", 0.18)],
    "Laptops": [("Gaming Laptops", 0.55), ("Business Laptops", 0.45)],
    "TVs": [("Smart TVs", 0.68), ("LED TVs", 0.32)],
    "Home Appliances": [("Refrigerators", 0.38), ("Air Conditioners", 0.34),
                         ("Washing Machines", 0.28)],
    "Accessories": [("Headphones", 0.42), ("Chargers & Cables", 0.33),
                    ("Phone Cases", 0.25)],
}
# Fixed price per unit (PKR) — units = revenue / price, rounded.
PRICES = {
    "Smartphones": 42000, "Feature Phones": 9000,
    "Gaming Laptops": 185000, "Business Laptops": 135000,
    "Smart TVs": 95000, "LED TVs": 55000,
    "Refrigerators": 68000, "Air Conditioners": 85000,
    "Washing Machines": 52000, "Headphones": 6500,
    "Chargers & Cables": 1800, "Phone Cases": 1200,
}
# Base channel shares of revenue (jittered +/- ~5% each month).
CHANNEL_SHARES = {"In-Store": 0.52, "Online": 0.33, "WhatsApp": 0.15}
# Base city shares of revenue (jittered +/- ~5% each month).
CITY_SHARES = {"Lahore": 0.34, "Karachi": 0.27, "Islamabad": 0.16,
               "Rawalpindi": 0.13, "Faisalabad": 0.10}

SALES_COLUMNS = ["month", "category", "product", "channel",
                 "units", "revenue_pkr"]
CITY_COLUMNS = ["month", "city", "revenue_pkr"]
AD_COLUMNS = ["month", "ad_spend_pkr"]


def jittered_shares(rng, base, sigma):
    """Multiply each base share by max(0.05, gauss(1, sigma)) and renormalise."""
    out = {k: v * max(0.05, rng.gauss(1.0, sigma)) for k, v in base.items()}
    total = sum(out.values())
    return {k: v / total for k, v in out.items()}


def allocate(total_pkr, weights):
    """Split total_pkr (a multiple of 100) across weights by largest
    remainder, in PKR 100 units, so the parts sum EXACTLY to total."""
    units100 = total_pkr // 100
    wsum = sum(weights)
    raw = [units100 * w / wsum for w in weights]
    floors = [int(r) for r in raw]
    leftover = units100 - sum(floors)
    order = sorted(range(len(weights)),
                   key=lambda i: (raw[i] - floors[i], weights[i]),
                   reverse=True)
    for i in order[:leftover]:
        floors[i] += 1
    return [f * 100 for f in floors]


def build_sales_rows():
    rng = random.Random(SEED)
    rows = []
    for month in MONTHS:
        cat = jittered_shares(rng, CATEGORY_SHARES, 0.08)
        chan = jittered_shares(rng, CHANNEL_SHARES, 0.05)
        combos = []  # (category, product, channel, weight)
        for category, products in PRODUCTS.items():
            for product, pshare in products:
                for channel, cshare in chan.items():
                    combos.append((category, product, channel,
                                   cat[category] * pshare * cshare))
        amounts = allocate(MONTHLY_REVENUE[month],
                           [c[3] for c in combos])
        for (category, product, channel, _), revenue in zip(combos, amounts):
            rows.append({
                "month": month,
                "category": category,
                "product": product,
                "channel": channel,
                "units": max(1, round(revenue / PRICES[product])),
                "revenue_pkr": revenue,
            })
    return rows


def build_city_rows():
    rng = random.Random(SEED + 1)  # separate stream, same determinism
    rows = []
    for month in MONTHS:
        city = jittered_shares(rng, CITY_SHARES, 0.05)
        amounts = allocate(MONTHLY_REVENUE[month],
                           [city[c] for c in CITY_SHARES])
        for city_name, revenue in zip(CITY_SHARES, amounts):
            rows.append({"month": month, "city": city_name,
                         "revenue_pkr": revenue})
    return rows


def write_csv(path, columns, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", type=Path,
                    default=ROOT / "data" / "raw")
    args = ap.parse_args()

    sales = build_sales_rows()
    cities = build_city_rows()
    ad = [{"month": m, "ad_spend_pkr": MONTHLY_AD_SPEND[m]} for m in MONTHS]

    write_csv(args.out_dir / "sales_monthly_SAMPLE.csv", SALES_COLUMNS, sales)
    write_csv(args.out_dir / "monthly_city_SAMPLE.csv", CITY_COLUMNS, cities)
    write_csv(args.out_dir / "monthly_ad_spend_SAMPLE.csv", AD_COLUMNS, ad)

    total = sum(r["revenue_pkr"] for r in sales)
    ad_total = sum(r["ad_spend_pkr"] for r in ad)
    print(f"Wrote {len(sales)} sales rows, {len(cities)} city rows, "
          f"{len(ad)} ad-spend rows; total revenue PKR {total:,}; "
          f"total ad spend PKR {ad_total:,}")


if __name__ == "__main__":
    main()
