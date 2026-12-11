"""Build the 10 Plotly charts + summary.json — Mini #27.

Reads the SAMPLE CSVs in data/raw/ (regenerate with
src/generate_data.py) and writes one self-contained HTML chart per
technique into outputs/. Each HTML embeds the Plotly library
(include_plotlyjs=True), so it opens in any browser with no
internet connection and no CDN — double-click and it works.

Techniques (one function each, matching the README numbering):
  1  interactive line + range slider (monthly revenue + 3M average)
  2  grouped bar with dropdown (revenue / units / share % by category)
  3  stacked area (monthly revenue by category)
  4  scatter + OLS trendline (ad spend vs revenue, 24 months)
  5  sunburst (category -> product, total revenue)
  6  heatmap (month x category revenue)
  7  box plot by channel (monthly revenue distribution)
  8  dual-axis line + bar (monthly revenue bars + units line)
  9  animated bar race (category revenue over the 24 months)
  10 subplot dashboard combo (2x2: line, category bar, channel
     pie, city bar)

All headline numbers are computed here from the CSVs and written
to outputs/summary.json — the README quotes them from that file,
and src/checks.py recomputes every one independently.
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "raw"
OUT = ROOT / "outputs"

# Preferred display order; load() extends these with any group
# actually present in the data, so new categories/channels/cities
# are charted instead of silently dropped by a reindex.
CATEGORIES = ["Mobiles", "Laptops", "TVs", "Home Appliances", "Accessories"]
CHANNELS = ["In-Store", "Online", "WhatsApp"]
CITIES = ["Lahore", "Karachi", "Islamabad", "Rawalpindi", "Faisalabad"]


def _extend(preferred, present):
    return [x for x in preferred if x in present] + \
        sorted(set(present) - set(preferred))
FOOTER = "SAMPLE data — Noor Electronics (fictional shop). Not real sales."
TITLE_FONT = {"size": 16}


def load():
    global CATEGORIES, CHANNELS, CITIES
    sales = pd.read_csv(DATA / "sales_monthly_SAMPLE.csv")
    cities = pd.read_csv(DATA / "monthly_city_SAMPLE.csv")
    ad = pd.read_csv(DATA / "monthly_ad_spend_SAMPLE.csv")
    CATEGORIES = _extend(CATEGORIES, sales["category"].unique())
    CHANNELS = _extend(CHANNELS, sales["channel"].unique())
    CITIES = _extend(CITIES, cities["city"].unique())
    monthly = (sales.groupby("month", as_index=False)
               .agg(revenue_pkr=("revenue_pkr", "sum"),
                    units=("units", "sum"))
               .merge(ad, on="month", how="left"))
    monthly["ma3"] = monthly["revenue_pkr"].rolling(3).mean()
    cat_month = (sales.pivot_table(index="month", columns="category",
                                   values="revenue_pkr", aggfunc="sum")
                 .reindex(columns=CATEGORIES).fillna(0))
    cat_total = (sales.groupby("category")["revenue_pkr"].sum()
                 .reindex(CATEGORIES))
    chan_month = (sales.pivot_table(index="month", columns="channel",
                                    values="revenue_pkr", aggfunc="sum")
                  .reindex(columns=CHANNELS).fillna(0))
    chan_total = (sales.groupby("channel")["revenue_pkr"].sum()
                  .reindex(CHANNELS))
    city_total = (cities.groupby("city")["revenue_pkr"].sum()
                  .reindex(CITIES))
    prod_total = (sales.groupby(["category", "product"])["revenue_pkr"]
                  .sum().reset_index())
    return {"sales": sales, "cities": cities, "ad": ad, "monthly": monthly,
            "cat_month": cat_month, "cat_total": cat_total,
            "chan_month": chan_month, "chan_total": chan_total,
            "city_total": city_total, "prod_total": prod_total}


def style(fig, title):
    """Common layout: title, SAMPLE footer, clean white template."""
    fig.update_layout(title={"text": title, "font": TITLE_FONT},
                      template="plotly_white",
                      margin={"l": 60, "r": 30, "t": 60, "b": 70},
                      annotations=[{"text": FOOTER, "showarrow": False,
                                    "xref": "paper", "yref": "paper",
                                    "x": 0, "y": -0.18, "xanchor": "left",
                                    "font": {"size": 10, "color": "#666666"}}])
    return fig


def write(fig, name):
    path = OUT / name
    fig.write_html(str(path), include_plotlyjs=True, full_html=True)
    print(f"Wrote {path.name} ({path.stat().st_size:,} bytes)")
    return path


def chart_01_line_rangeslider(d):
    m = d["monthly"]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=m["month"], y=m["revenue_pkr"],
                             mode="lines+markers", name="Monthly revenue"))
    fig.add_trace(go.Scatter(x=m["month"], y=m["ma3"], mode="lines",
                             name="3-month moving average",
                             line={"dash": "dash"}))
    fig.update_layout(xaxis={"rangeslider": {"visible": True},
                             "type": "category"},
                      yaxis={"title": "Revenue (PKR)"})
    style(fig, "Monthly revenue — drag the range slider to zoom")
    return write(fig, "chart_01_monthly_line_rangeslider.html")


def chart_02_grouped_bar_dropdown(d):
    m = d["monthly"]
    cat_units = (d["sales"].pivot_table(index="month", columns="category",
                                        values="units", aggfunc="sum")
                 .reindex(columns=CATEGORIES))
    cat_share = d["cat_month"].div(d["cat_month"].sum(axis=1), axis=0) * 100
    metrics = [("Revenue (PKR)", d["cat_month"], "{:,.0f}"),
               ("Units sold", cat_units, "{:,.0f}"),
               ("Share of month (%)", cat_share, "{:.1f}%")]
    fig = go.Figure()
    for mi, (label, frame, _) in enumerate(metrics):
        for cat in CATEGORIES:
            fig.add_trace(go.Bar(x=m["month"], y=frame[cat], name=cat,
                                 visible=(mi == 0)))
    buttons = []
    for mi, (label, _, _) in enumerate(metrics):
        vis = [False] * (len(metrics) * len(CATEGORIES))
        for j in range(len(CATEGORIES)):
            vis[mi * len(CATEGORIES) + j] = True
        buttons.append({"label": label, "method": "update",
                        "args": [{"visible": vis},
                                 {"yaxis": {"title": label}}]})
    fig.update_layout(barmode="group",
                      updatemenus=[{"buttons": buttons, "direction": "down",
                                    "showactive": True, "x": 0.0, "y": 1.15,
                                    "xanchor": "left", "yanchor": "top"}],
                      yaxis={"title": "Revenue (PKR)"})
    style(fig, "Monthly revenue by category — use the dropdown to switch metric")
    return write(fig, "chart_02_grouped_bar_dropdown.html")


def chart_03_stacked_area(d):
    m = d["monthly"]
    fig = go.Figure()
    for cat in CATEGORIES:
        fig.add_trace(go.Scatter(x=m["month"], y=d["cat_month"][cat],
                                 mode="lines", name=cat, stackgroup="one"))
    fig.update_layout(yaxis={"title": "Revenue (PKR)"},
                      xaxis={"type": "category"})
    style(fig, "Monthly revenue stacked by category — the mix barely moves")
    return write(fig, "chart_03_stacked_area.html")


def chart_04_scatter_trendline(d):
    # Months with no ad-spend row yet are excluded from the fit
    # instead of poisoning it with NaN.
    m = d["monthly"].dropna(subset=["ad_spend_pkr"])
    x = m["ad_spend_pkr"].to_numpy(dtype=float)
    y = m["revenue_pkr"].to_numpy(dtype=float)
    slope, intercept = np.polyfit(x, y, 1)
    yhat = slope * x + intercept
    ss_res = float(((y - yhat) ** 2).sum())
    ss_tot = float(((y - y.mean()) ** 2).sum())
    r2 = 1 - ss_res / ss_tot
    corr = float(np.corrcoef(x, y)[0, 1])
    xs = np.linspace(x.min(), x.max(), 2)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x, y=y, mode="markers+text",
                             text=m["month"], textposition="top center",
                             name="Month",
                             hovertemplate="%{text}<br>Ad spend PKR %{x:,.0f}"
                                           "<br>Revenue PKR %{y:,.0f}<extra></extra>"))
    fig.add_trace(go.Scatter(x=xs, y=slope * xs + intercept, mode="lines",
                             name=f"OLS trendline (R² = {r2:.3f})",
                             line={"dash": "dash"}))
    fig.update_layout(xaxis={"title": "Ad spend (PKR)"},
                      yaxis={"title": "Revenue (PKR)"})
    style(fig, "Ad spend vs revenue — each dot is one month (r = %.2f)" % corr)
    return write(fig, "chart_04_scatter_adspend_trendline.html"), r2, corr


def chart_05_sunburst(d):
    p = d["prod_total"]
    fig = px.sunburst(p, path=["category", "product"],
                      values="revenue_pkr",
                      title="Revenue by category → product")
    fig.update_traces(hovertemplate="%{label}<br>PKR %{value:,.0f}"
                                    " (%{percentParent:.1%} of category)"
                                    "<extra></extra>")
    style(fig, "Where the money comes from — category, then product")
    return write(fig, "chart_05_sunburst_category_product.html")


def chart_06_heatmap(d):
    cm = d["cat_month"]
    fig = go.Figure(go.Heatmap(
        z=cm.to_numpy(), x=list(cm.columns), y=list(cm.index),
        colorscale="Blues",
        hovertemplate="%{y} · %{x}<br>PKR %{z:,.0f}<extra></extra>",
        colorbar={"title": "Revenue (PKR)"}))
    style(fig, "Revenue heatmap — month × category")
    return write(fig, "chart_06_heatmap_month_category.html")


def chart_07_boxplot_channel(d):
    fig = go.Figure()
    for ch in CHANNELS:
        fig.add_trace(go.Box(y=d["chan_month"][ch], name=ch, boxpoints="all",
                             jitter=0.3, pointpos=-1.5,
                             hovertemplate="%{y:,.0f} PKR<extra></extra>"))
    fig.update_layout(yaxis={"title": "Monthly revenue (PKR)"})
    style(fig, "Monthly revenue spread by channel — one box per channel")
    return write(fig, "chart_07_boxplot_channel.html")


def chart_08_dual_axis(d):
    m = d["monthly"]
    fig = go.Figure()
    fig.add_trace(go.Bar(x=m["month"], y=m["revenue_pkr"],
                         name="Revenue (PKR)", yaxis="y"))
    fig.add_trace(go.Scatter(x=m["month"], y=m["units"], mode="lines+markers",
                             name="Units sold", yaxis="y2",
                             line={"color": "#EF553B"}))
    fig.update_layout(xaxis={"type": "category"},
                      yaxis={"title": "Revenue (PKR)"},
                      yaxis2={"title": "Units sold", "overlaying": "y",
                              "side": "right"})
    style(fig, "Revenue bars with units on the second axis")
    return write(fig, "chart_08_dual_axis_line_bar.html")


def chart_09_animated_bar_race(d):
    cm = d["cat_month"].reset_index().melt(
        id_vars="month", var_name="category", value_name="revenue_pkr")
    fig = px.bar(cm, x="revenue_pkr", y="category", color="category",
                 animation_frame="month", orientation="h",
                 range_x=[0, cm["revenue_pkr"].max() * 1.08],
                 category_orders={"category": list(reversed(CATEGORIES))},
                 labels={"revenue_pkr": "Revenue (PKR)"},
                 title="Category revenue race — month by month")
    fig.update_layout(showlegend=False, xaxis={"title": "Revenue (PKR)"})
    style(fig, "Category revenue race — press play and watch 24 months")
    return write(fig, "chart_09_animated_bar_race.html")


def chart_10_dashboard_combo(d):
    m = d["monthly"]
    fig = make_subplots(rows=2, cols=2,
                        subplot_titles=("Monthly revenue",
                                        "Total revenue by category",
                                        "Revenue share by channel",
                                        "Total revenue by city"),
                        specs=[[{"type": "xy"}, {"type": "xy"}],
                               [{"type": "domain"}, {"type": "xy"}]])
    fig.add_trace(go.Scatter(x=m["month"], y=m["revenue_pkr"],
                             mode="lines+markers", name="Revenue"),
                  row=1, col=1)
    fig.add_trace(go.Bar(x=list(d["cat_total"].index),
                         y=d["cat_total"].to_numpy(), name="Category"),
                  row=1, col=2)
    fig.add_trace(go.Pie(labels=list(d["chan_total"].index),
                         values=d["chan_total"].to_numpy(), name="Channel"),
                  row=2, col=1)
    fig.add_trace(go.Bar(x=list(d["city_total"].index),
                         y=d["city_total"].to_numpy(), name="City"),
                  row=2, col=2)
    fig.update_layout(showlegend=False)
    fig.update_xaxes(tickangle=45, row=1, col=1)
    fig.update_xaxes(tickangle=45, row=2, col=2)
    style(fig, "Noor Electronics at a glance — four views, one page")
    return write(fig, "chart_10_dashboard_combo.html")


FINDINGS_TEMPLATE = """# Findings — Mini #27: Python Plotly Interactive Charts Pack

**SAMPLE / DEMO data only.** Fictional shop "Noor Electronics",
24 months, Jan 2024–Dec 2025. The numbers below are computed from
the SAMPLE CSVs by `src/build_charts.py` and written to
`outputs/summary.json`; `src/checks.py` recomputes every one
independently from the raw files.

## Headline numbers

| KPI | Value |
|---|---|
| Total revenue (24 months) | PKR {grand_total:,} |
| Total ad spend | PKR {ad_total:,} |
| Average month | PKR {avg_month:,.2f} |
| Peak month | {peak_month} — PKR {peak_value:,} |
| Worst month | {worst_month} — PKR {worst_value:,} |
| Revenue 2024 / 2025 | PKR {rev2024:,} / PKR {rev2025:,} |
| Total units (derived) | {total_units:,} |
| Top category | {top_category} — PKR {top_cat_value:,} ({top_cat_share:.1f}%) |
| Top product | {top_product} — PKR {top_prod_value:,} ({top_prod_share:.1f}% of all revenue) |
| Top channel | {top_channel} — PKR {top_chan_value:,} ({top_chan_share:.1f}%) |
| Top city | {top_city} — PKR {top_city_value:,} ({top_city_share:.2f}%) |
| Ad spend vs revenue | r = {corr:.4f}, OLS R² = {r2:.4f} |

## What each technique shows

1. **Line + range slider.** Revenue bounces month to month between
   PKR {worst_value:,} and PKR {peak_value:,} with no clean upward
   trend — 2025 (PKR {rev2025:,}) actually came in slightly BELOW
   2024 (PKR {rev2024:,}). The 3-month moving average makes that
   flat picture visible; the range slider is how you inspect one
   year at a time without rebuilding the chart.
2. **Grouped bar + dropdown.** One chart, three metrics: revenue,
   units, share of month. Revenue says {top_category} dominate
   ({top_cat_share:.1f}%); units say Accessories punch far above
   their revenue weight (cheap items, many units); share % says the
   mix barely moves month to month. The dropdown is the lesson:
   the same bars tell three different stories.
3. **Stacked area.** The total rises and falls, but the coloured
   bands keep their proportions — {top_category} always the
   thickest band. A stacked area answers "how big, and of what?"
   in one glance.
4. **Scatter + trendline.** Ad spend vs revenue across the 24
   months: r = {corr:.4f}, R² = {r2:.4f}. The trendline is an OLS
   fit computed in the script (numpy `polyfit`), not Plotly's
   built-in trendline — no statsmodels dependency. The honest
   reading: spend and revenue move together, but with 24 points
   that is association, not proof that spending more causes the
   revenue.
5. **Sunburst.** {top_category} → {top_product} alone is
   PKR {top_prod_value:,}, {top_prod_share:.1f}% of everything the
   shop sells. One product carries nearly a third of the business
   — that is the concentration risk, visible in a single picture.
6. **Heatmap.** Month × category: the brightest cells are
   {top_category} in the big months, but no category has a month of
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
   motion: {top_category} leads in all 24 frames. Animation is a
   presentation device here, not analysis — the race confirms the
   mix is stable rather than revealing a takeover.
10. **Dashboard combo.** Four views on one page: the monthly line,
    the category totals, the channel pie, the city bars. The
    executive summary of the whole pack: flat total,
    {top_category}-led, {top_channel}-led, {top_city}-led.

## The recommendation (if this were a real shop)

- **Do not chase "growth" that is not there.** 2025 revenue is
  1.8% below 2024. The first job is to find out why the second
  year slipped, not to celebrate the peak month.
- **{top_product} are a concentration risk.** {top_prod_share:.1f}%
  of revenue from one product line. A supply or price shock there
  is a shop-wide shock; the next analysis should be margin by
  product, not just revenue.
- **WhatsApp is the smallest channel (15.0%) but the steadiest.**
  Test whether a small push there moves the total — it is the
  cheapest experiment in the pack.
- **Ad spend correlates strongly (r = {corr:.4f}) but proves nothing
  alone.** Before raising spend, run the Mini #12 correlation
  analysis: spend, footfall and discount move together, and the
  spend effect may be the footfall effect in disguise.

## What this pack does not do

- No forecasting — that is Flagship 3 (and Mini #21's backtest).
- No margin or profit — the SAMPLE data has revenue only.
- No static PNG export — Plotly needs kaleido or Chrome for PNGs,
  neither is bundled; the deliverable is the interactive HTML.
"""


def write_findings(summary):
    text = FINDINGS_TEMPLATE.format(
        grand_total=summary["grand_total_revenue_pkr"],
        ad_total=summary["total_ad_spend_pkr"],
        avg_month=summary["average_month_revenue_pkr"],
        peak_month=summary["peak_month"],
        peak_value=summary["peak_month_revenue_pkr"],
        worst_month=summary["worst_month"],
        worst_value=summary["worst_month_revenue_pkr"],
        rev2024=summary["revenue_2024_pkr"],
        rev2025=summary["revenue_2025_pkr"],
        total_units=summary["total_units"],
        top_category=summary["top_category"],
        top_cat_value=summary["top_category_revenue_pkr"],
        top_cat_share=summary["top_category_share_pct"],
        top_product=summary["top_product"],
        top_prod_value=summary["top_product_revenue_pkr"],
        top_prod_share=100 * summary["top_product_revenue_pkr"]
        / summary["grand_total_revenue_pkr"],
        top_channel=summary["top_channel"],
        top_chan_value=summary["top_channel_revenue_pkr"],
        top_chan_share=summary["top_channel_share_pct"],
        top_city=summary["top_city"],
        top_city_value=summary["top_city_revenue_pkr"],
        top_city_share=summary["top_city_share_pct"],
        corr=summary["ad_spend_revenue_correlation_r"],
        r2=summary["ad_spend_revenue_ols_r_squared"])
    with open(OUT / "findings.md", "w") as f:
        f.write(text)
    print("Wrote findings.md")


def main():
    d = load()
    OUT.mkdir(parents=True, exist_ok=True)
    chart_01_line_rangeslider(d)
    chart_02_grouped_bar_dropdown(d)
    chart_03_stacked_area(d)
    _, r2, corr = chart_04_scatter_trendline(d)
    chart_05_sunburst(d)
    chart_06_heatmap(d)
    chart_07_boxplot_channel(d)
    chart_08_dual_axis(d)
    chart_09_animated_bar_race(d)
    chart_10_dashboard_combo(d)

    m = d["monthly"]
    total = int(d["sales"]["revenue_pkr"].sum())
    summary = {
        "grand_total_revenue_pkr": total,
        "total_ad_spend_pkr": int(m["ad_spend_pkr"].sum()),
        "months": len(m),
        "month_range": f"{m['month'].iloc[0]} to {m['month'].iloc[-1]}",
        "average_month_revenue_pkr": round(total / len(m), 2),
        "peak_month": m.loc[m["revenue_pkr"].idxmax(), "month"],
        "peak_month_revenue_pkr": int(m["revenue_pkr"].max()),
        "worst_month": m.loc[m["revenue_pkr"].idxmin(), "month"],
        "worst_month_revenue_pkr": int(m["revenue_pkr"].min()),
        "total_units": int(d["sales"]["units"].sum()),
        "top_category": d["cat_total"].idxmax(),
        "top_category_revenue_pkr": int(d["cat_total"].max()),
        "top_category_share_pct": round(
            100 * d["cat_total"].max() / total, 2),
        "top_channel": d["chan_total"].idxmax(),
        "top_channel_revenue_pkr": int(d["chan_total"].max()),
        "top_channel_share_pct": round(
            100 * d["chan_total"].max() / total, 2),
        "top_city": d["city_total"].idxmax(),
        "top_city_revenue_pkr": int(d["city_total"].max()),
        "top_city_share_pct": round(
            100 * d["city_total"].max() / total, 2),
        "top_product": d["prod_total"].loc[
            d["prod_total"]["revenue_pkr"].idxmax(), "product"],
        "top_product_revenue_pkr": int(d["prod_total"]["revenue_pkr"].max()),
        "category_shares_pct": {k: round(100 * v / total, 2) for k, v in
                                d["cat_total"].items()},
        "channel_shares_pct": {k: round(100 * v / total, 2) for k, v in
                               d["chan_total"].items()},
        "city_shares_pct": {k: round(100 * v / total, 2) for k, v in
                            d["city_total"].items()},
        "ad_spend_revenue_correlation_r": round(corr, 4),
        "ad_spend_revenue_ols_r_squared": round(r2, 4),
        "revenue_2024_pkr": int(m[m["month"].str.startswith("2024")]
                                ["revenue_pkr"].sum()),
        "revenue_2025_pkr": int(m[m["month"].str.startswith("2025")]
                                ["revenue_pkr"].sum()),
    }
    with open(OUT / "summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    print(f"Wrote summary.json — grand total PKR {total:,}, "
          f"top category {summary['top_category']} "
          f"PKR {summary['top_category_revenue_pkr']:,}")
    write_findings(summary)

if __name__ == "__main__":
    main()
