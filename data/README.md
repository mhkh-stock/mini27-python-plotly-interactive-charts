# Mini #27 — data dictionary (SAMPLE / DEMO only)

Fictional shop "Noor Electronics" (Lahore), 24 months, Jan 2024–Dec 2025.
The shop, the months and every number are invented for teaching — the
Plotly techniques are real, the business is not. Regenerate exactly
with `python3 src/generate_data.py` (seed 27, deterministic).

## Reconciliation with the library

The monthly revenue totals are copied EXACTLY from Mini #12
(`monthly_stats_SAMPLE.csv`, seed 131) — the same shop, the same 24
months — so the minis agree on the headline number:

- **Grand total revenue PKR 124,817,600** (24 months)
- **Total ad spend PKR 7,034,000** (same 24 months)

Each month's revenue is split across categories, products and
channels by weighted shares with a small monthly jitter, and across
cities in a second file. The split uses largest-remainder allocation
in PKR 100 units, so every monthly total — and therefore the grand
total — is exact to the rupee. `src/checks.py` re-verifies all 24
monthly totals against Mini #12's values.

## data/raw/sales_monthly_SAMPLE.csv (864 rows + header)

24 months × 12 products × 3 channels.

| Column | Meaning |
|---|---|
| `month` | Month, `yyyy-mm`, Jan 2024–Dec 2025, consecutive, no gaps |
| `category` | Product category: Mobiles, Laptops, TVs, Home Appliances, Accessories |
| `product` | Product inside the category (12 in total — see below) |
| `channel` | Sales channel: In-Store, Online, WhatsApp |
| `units` | Units sold that month for that product × channel (count) |
| `revenue_pkr` | Revenue that month for that product × channel, PKR (whole PKR 100) |

Products and their fixed within-category shares / prices:

| Category | Product | Share | Price (PKR) |
|---|---|---|---|
| Mobiles | Smartphones | 82% | 42,000 |
| Mobiles | Feature Phones | 18% | 9,000 |
| Laptops | Gaming Laptops | 55% | 185,000 |
| Laptops | Business Laptops | 45% | 135,000 |
| TVs | Smart TVs | 68% | 95,000 |
| TVs | LED TVs | 32% | 55,000 |
| Home Appliances | Refrigerators | 38% | 68,000 |
| Home Appliances | Air Conditioners | 34% | 85,000 |
| Home Appliances | Washing Machines | 28% | 52,000 |
| Accessories | Headphones | 42% | 6,500 |
| Accessories | Chargers & Cables | 33% | 1,800 |
| Accessories | Phone Cases | 25% | 1,200 |

Base shares (jittered a little each month): Mobiles 38%, Laptops 22%,
TVs 16%, Home Appliances 14%, Accessories 10%; channels In-Store 52%,
Online 33%, WhatsApp 15%.

## data/raw/monthly_city_SAMPLE.csv (120 rows + header)

24 months × 5 cities. Same monthly totals as the sales file, split by
city. Base shares: Lahore 34%, Karachi 27%, Islamabad 16%,
Rawalpindi 13%, Faisalabad 10% (jittered a little each month).

| Column | Meaning |
|---|---|
| `month` | Month, `yyyy-mm` |
| `city` | City: Lahore, Karachi, Islamabad, Rawalpindi, Faisalabad |
| `revenue_pkr` | Revenue that month in that city, PKR (whole PKR 100) |

## data/raw/monthly_ad_spend_SAMPLE.csv (24 rows + header)

| Column | Meaning |
|---|---|
| `month` | Month, `yyyy-mm` |
| `ad_spend_pkr` | Advertising spend that month, PKR (identical to Mini #12) |

## Known quirks

- **Units are derived, not counted.** `units = round(revenue / price)`
  per product, so `units × price` is close to revenue but not exactly
  equal to it — the product mix inside a row is not a single price.
  That is why this pack's total units (8,275) do NOT equal Mini #12's
  units (14,649): Mini #12 modelled units on its own driver, this
  pack derives them from revenue. Revenue — the number every chart
  is built on — reconciles exactly; units are a derived convenience,
  and the README says so.
- **Category shares are stable by design.** The jitter is small
  (±8%), so the stacked area and the bar race show a steady mix with
  a moving total — the point of the pack is the chart techniques,
  not a dramatic mix shift.
- **n = 24 months is small.** The ad-spend correlation (r = 0.8624)
  is the same planted relationship Mini #12 found; with 24 points
  the confidence band is wide, and the pack says so instead of
  hiding it.
