# Findings — Mini #27: Python Plotly Interactive Charts Pack

**SAMPLE / DEMO data only.** Fictional shop "Noor Electronics",
24 months, Jan 2024–Dec 2025. The numbers below are computed from
the SAMPLE CSVs by `src/build_charts.py` and written to
`outputs/summary.json`; `src/checks.py` recomputes every one
independently from the raw files.

## Headline numbers

| KPI | Value |
|---|---|
| Total revenue (24 months) | PKR 124,817,600 |
| Total ad spend | PKR 7,034,000 |
| Average month | PKR 5,200,733.33 |
| Peak month | 2025-04 — PKR 6,837,700 |
| Worst month | 2024-05 — PKR 3,784,000 |
| Revenue 2024 / 2025 | PKR 62,988,700 / PKR 61,828,900 |
| Total units (derived) | 8,275 |
| Top category | Mobiles — PKR 47,304,100 (37.9%) |
| Top product | Smartphones — PKR 38,789,600 (31.1% of all revenue) |
| Top channel | In-Store — PKR 64,910,900 (52.0%) |
| Top city | Lahore — PKR 42,833,600 (34.32%) |
| Ad spend vs revenue | r = 0.8624, OLS R² = 0.7437 |

## What each technique shows

1. **Line + range slider.** Revenue bounces month to month between
   PKR 3,784,000 and PKR 6,837,700 with no clean upward
   trend — 2025 (PKR 61,828,900) actually came in slightly BELOW
   2024 (PKR 62,988,700). The 3-month moving average makes that
   flat picture visible; the range slider is how you inspect one
   year at a time without rebuilding the chart.
2. **Grouped bar + dropdown.** One chart, three metrics: revenue,
   units, share of month. Revenue says Mobiles dominate
   (37.9%); units say Accessories punch far above
   their revenue weight (cheap items, many units); share % says the
   mix barely moves month to month. The dropdown is the lesson:
   the same bars tell three different stories.
3. **Stacked area.** The total rises and falls, but the coloured
   bands keep their proportions — Mobiles always the
   thickest band. A stacked area answers "how big, and of what?"
   in one glance.
4. **Scatter + trendline.** Ad spend vs revenue across the 24
   months: r = 0.8624, R² = 0.7437. The trendline is an OLS
   fit computed in the script (numpy `polyfit`), not Plotly's
   built-in trendline — no statsmodels dependency. The honest
   reading: spend and revenue move together, but with 24 points
   that is association, not proof that spending more causes the
   revenue.
5. **Sunburst.** Mobiles → Smartphones alone is
   PKR 38,789,600, 31.1% of everything the
   shop sells. One product carries nearly a third of the business
   — that is the concentration risk, visible in a single picture.
6. **Heatmap.** Month × category: the brightest cells are
   Mobiles in the big months, but no category has a month of
   its own — the whole shop rises and falls together. A heatmap is
   the fastest way to spot a cell that breaks the pattern; here,
   none does.
7. **Box plot by channel.** In-Store has the highest median monthly
   revenue and the widest spread; WhatsApp is the smallest and the
   steadiest. Boxes show the distribution, not just the total —
   the channel totals alone would hide that.
8. **Dual axis.** Revenue bars with units on the second axis: the
   two lines do NOT move together. Months with high revenue are
   not the months with the most units — expensive items (laptops,
   TVs) drive revenue, cheap items drive units. One axis would
   have hidden that completely.
9. **Animated bar race.** The same story as the stacked area, in
   motion: Mobiles leads in all 24 frames. Animation is a
   presentation device here, not analysis — the race confirms the
   mix is stable rather than revealing a takeover.
10. **Dashboard combo.** Four views on one page: the monthly line,
    the category totals, the channel pie, the city bars. The
    executive summary of the whole pack: flat total,
    Mobiles-led, In-Store-led, Lahore-led.

## The recommendation (if this were a real shop)

- **Do not chase "growth" that is not there.** 2025 revenue is
  1.8% below 2024. The first job is to find out why the second
  year slipped, not to celebrate the peak month.
- **Smartphones are a concentration risk.** 31.1%
  of revenue from one product line. A supply or price shock there
  is a shop-wide shock; the next analysis should be margin by
  product, not just revenue.
- **WhatsApp is the smallest channel (15.0%) but the steadiest.**
  Test whether a small push there moves the total — it is the
  cheapest experiment in the pack.
- **Ad spend correlates strongly (r = 0.8624) but proves nothing
  alone.** Before raising spend, run the Mini #12 correlation
  analysis: spend, footfall and discount move together, and the
  spend effect may be the footfall effect in disguise.

## What this pack does not do

- No forecasting — that is Flagship 3 (and Mini #21's backtest).
- No margin or profit — the SAMPLE data has revenue only.
- No static PNG export — Plotly needs kaleido or Chrome for PNGs,
  neither is bundled; the deliverable is the interactive HTML.
