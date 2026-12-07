# Mini #27 — Python Plotly Interactive Charts Pack

**Status:** built, not yet published — repo will be
https://github.com/mhkh-stock/mini27-python-plotly-interactive-charts

**SAMPLE / DEMO data only.** Fictional store, fictional sales,
fictional numbers. Never claimed as real client work.

The interactive companion to Mini #23's static matplotlib pack: the
same "Noor Electronics" shop, now as 10 interactive Plotly charts —
one technique per self-contained HTML file. Each file embeds the
Plotly library, so it opens in any browser with no internet
connection and no install: double-click and it works. Ten Plotly
techniques, each answering a question a store owner would actually
ask: is the business really growing, which category carries the
shop, does ad spend move revenue, and where is the money
concentrated? Every number is recomputed independently from the raw
CSVs by `src/checks.py`. This pack is the interactive-visualisation
skill base for Flagship 3 (Sales Forecasting, due 18 Dec 2026).

## Business question

"Our static charts show the numbers — but can the owner *explore*
them: zoom into one year, switch metrics, and see the story move?"

## What is inside

| File | What it does |
|---|---|
| `outputs/findings.md` | The teaching write-up: headline numbers + what each technique shows |
| `outputs/summary.json` | Every verified headline number, machine-readable |
| `outputs/chart_01_monthly_line_rangeslider.html` | Technique 1 — monthly revenue line + range slider + 3M average |
| `outputs/chart_02_grouped_bar_dropdown.html` | Technique 2 — grouped bar by category, dropdown switches metric |
| `outputs/chart_03_stacked_area.html` | Technique 3 — monthly revenue stacked by category |
| `outputs/chart_04_scatter_adspend_trendline.html` | Technique 4 — ad spend vs revenue scatter + OLS trendline |
| `outputs/chart_05_sunburst_category_product.html` | Technique 5 — sunburst, category → product |
| `outputs/chart_06_heatmap_month_category.html` | Technique 6 — heatmap, month × category |
| `outputs/chart_07_boxplot_channel.html` | Technique 7 — box plot of monthly revenue by channel |
| `outputs/chart_08_dual_axis_line_bar.html` | Technique 8 — dual-axis: revenue bars + units line |
| `outputs/chart_09_animated_bar_race.html` | Technique 9 — animated bar race of category revenue |
| `outputs/chart_10_dashboard_combo.html` | Technique 10 — 2×2 subplot dashboard combo |
| `data/raw/sales_monthly_SAMPLE.csv` | 864 rows: month × product × channel (the charts' source) |
| `data/raw/monthly_city_SAMPLE.csv` | 120 rows: month × city revenue |
| `data/raw/monthly_ad_spend_SAMPLE.csv` | 24 rows: month × ad spend |
| `data/README.md` | Data dictionary + how the story was weighted |
| `src/generate_data.py` | Regenerates the SAMPLE CSVs (seed 27, deterministic) |
| `src/build_charts.py` | The 10 Plotly techniques + summary.json |
| `src/checks.py` | Checks as code — see the check count in the table below |
| `requirements.txt` | plotly + pandas + numpy (pinned, verified on Python 3.12) |

To open a chart: download the repo (or just the one HTML file) and
double-click it in any browser. No server, no internet, no install.

## Key numbers (real numbers, recomputed from the CSVs)

| KPI | Value |
|---|---|
| Months | 24 (Jan 2024 – Dec 2025) |
| Total revenue | PKR 124,817,600 |
| Total ad spend | PKR 7,034,000 |
| Average month | PKR 5,200,733.33 |
| Revenue 2024 → 2025 | PKR 62,988,700 → PKR 61,828,900 |
| Peak month | 2025-04 — PKR 6,837,700 |
| Worst month | 2024-05 — PKR 3,784,000 |
| Total units (derived) | 8,275 |
| Top category | Mobiles — PKR 47,304,100 (37.9%) |
| Top product | Smartphones — PKR 38,789,600 (31.1% of all revenue) |
| Top channel | In-Store — PKR 64,910,900 (52.0%) |
| Top city | Lahore — PKR 42,833,600 (34.32%) |
| Ad spend vs revenue | r = 0.8624, OLS R² = 0.7437 |
| Checks | 218 passing (`python3 src/checks.py`) |

The grand total reconciles EXACTLY with Mini #12 (PKR 124,817,600):
the monthly revenue totals are copied from Mini #12's file, and
`src/checks.py` re-verifies all 24 months to the rupee.

## The 10 techniques

| # | Technique | Plotly pattern | What it answers |
|---|---|---|---|
| 1 | Line + range slider | `go.Scatter` + `rangeslider` | What does the trend look like — and one year at a time? |
| 2 | Grouped bar + dropdown | `updatemenus` toggling trace sets | Same bars, three metrics — which story changes? |
| 3 | Stacked area | `stackgroup="one"` | How big is each month, and of what? |
| 4 | Scatter + trendline | `np.polyfit` OLS line, hand-drawn | Does ad spend move with revenue — and how tightly? |
| 5 | Sunburst | `px.sunburst`, category → product | Where is the money concentrated? |
| 6 | Heatmap | `go.Heatmap`, month × category | Which month × category cell breaks the pattern? |
| 7 | Box plot by channel | `go.Box`, one box per channel | How steady is each channel, month to month? |
| 8 | Dual-axis line + bar | `yaxis2` overlay | Do revenue and units move together? (They don't.) |
| 9 | Animated bar race | `px.bar` + `animation_frame` | Does any category take over across 24 months? |
| 10 | Dashboard combo | `make_subplots` 2×2 | The whole shop on one page — line, bars, pie, bars |

## What the pack teaches

1. **Interactivity is exploration, not decoration.** The range
   slider and the dropdown do not make the chart prettier — they
   let the reader ask the next question without rebuilding
   anything. A static chart answers one question; chart 2 answers
   three from the same bars.
2. **Revenue and units are different stories.** Mobiles are 37.9%
   of revenue but a small share of units; Accessories are the
   reverse. The dual-axis chart (technique 8) is the only one that
   shows both at once — and the two lines do not move together.
3. **Concentration is visible in one picture.** Smartphones alone
   are 31.1% of all revenue (sunburst, technique 5). A pie chart
   would have shown the same number; the sunburst shows it *and*
   the category it sits inside.
4. **A trendline is a calculation, not a decoration.** The scatter's
   OLS line is fitted in the script with `numpy.polyfit` (r =
   0.8624, R² = 0.7437) — Plotly's built-in trendline was avoided
   on purpose, because it needs statsmodels. Knowing what your
   line is made of is part of the technique.
5. **A heatmap finds the exception; here there is none.** Every
   category rises and falls with the shop as a whole. That *is*
   the finding: there is no hidden seasonal category to chase.

## Verified numbers

| KPI | Value |
|---|---|
| Total revenue | PKR 124,817,600 |
| Top category / channel / city | Mobiles PKR 47,304,100 / In-Store PKR 64,910,900 / Lahore PKR 42,833,600 |
| Ad spend correlation / R² | 0.8624 / 0.7437 |
| Peak / worst month | 2025-04 PKR 6,837,700 / 2024-05 PKR 3,784,000 |
| Checks | 218 passing (`python3 src/checks.py`) |

Verification: `python3 src/checks.py` — every headline number is
recomputed from the raw CSVs with the standard library only (no
pandas, no plotly) and compared against every output file: all 24
monthly totals agree with Mini #12 to the rupee; category, channel
and city shares each sum to 100%; the OLS r and R² are recomputed
with plain arithmetic; every HTML file is checked to exist, to be
self-contained (over 1 MB of embedded Plotly.js), and to contain
the data values it was built from; the generator is re-run and
byte-compared for determinism (see `src/checks.py`).

## How to run it

1. Install the dependencies: `pip install -r requirements.txt`.
2. Open any file in `outputs/` in a browser — that is the deliverable.
3. Read `outputs/findings.md` — the teaching write-up.
4. To regenerate the sample data: `python3 src/generate_data.py`.
5. To rebuild the charts: `python3 src/build_charts.py`.
6. To check it: `python3 src/checks.py`.
7. To practise on your own data: replace the raw CSVs (same
   columns) and re-run steps 5–6 only — do NOT re-run step 4, it
   regenerates the sample data and would overwrite your files.

## Two traps this pack teaches

- **A second axis can lie by scale.** Technique 8 puts units on a
  second axis on purpose — but a careless second axis can make two
  unrelated lines look correlated. Always read both axis labels
  before believing a dual-axis chart, including this pack's.
- **Animation is a presentation device, not analysis.** The bar
  race (technique 9) is fun to watch and confirms the mix is
  stable — it discovers nothing the stacked area (technique 3)
  does not already show. Animate to present; analyse with the
  static views.

## Limits

- **SAMPLE data only.** The store, the sales and the "findings"
  are invented to teach the techniques. The Plotly patterns are
  real.
- **HTML only — no static PNG export.** Plotly needs kaleido or a
  headless Chrome to export PNGs; neither is bundled, so the
  deliverable is the interactive HTML. Screenshots can be taken
  from any browser.
- **Each HTML file is ~4.6 MB** because the Plotly library is
  embedded in every file so it opens offline anywhere. That is the
  price of self-contained: 10 charts ≈ 46 MB in total.
- **Units are derived from revenue** (`units = round(revenue /
  price)`), not counted — so this pack's total units (8,275) do
  NOT equal Mini #12's units (14,649), which were modelled on
  their own driver. Revenue reconciles exactly; units are a
  derived convenience. See `data/README.md`.
- **24 months is small.** The ad-spend correlation (r = 0.8624)
  is the same planted relationship Mini #12 found; with 24 points
  the confidence band is wide, and correlation is not causation.
