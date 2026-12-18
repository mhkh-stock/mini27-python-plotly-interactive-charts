# Mini #27 — Python Plotly Interactive Charts Pack: Full Documentation

I am Muhammad Hashir. This document explains my Mini #27 project in full. It covers what I built,
why I built it, what data it uses, how the code works, what it produces, and where its limits are.
Every number in this document comes from the code and data in this repository. I recomputed the
numbers before writing them down.

## 1. Overview

This project is a pack of 10 interactive charts built with Plotly in Python. Each chart is one self-
contained HTML file in the `outputs/` folder. Each file embeds the full Plotly library inside
itself. That means a chart opens in any browser with no internet connection. It also opens with no
server and no software install. The reader double-clicks the file and the chart works.

Each chart teaches one Plotly technique. The techniques are a line chart with a range slider, a
grouped bar chart with a dropdown, a stacked area chart, a scatter plot with a trendline, a sunburst
chart, a heatmap, a box plot, a dual-axis chart, an animated bar race, and a 2x2 dashboard made of
subplots.

The charts use SAMPLE data only. The shop in the data is called Noor Electronics. That shop is
fictional. The sales are fictional. The numbers are invented for teaching. I never claim this as
real client work. The Plotly techniques are real, and they transfer to real data.

This pack is the interactive companion to my Mini #23 project. Mini #23 used static charts made with
matplotlib. This pack asks the next question. It asks what changes when the reader can explore the
chart. The reader can zoom into one year. The reader can switch the metric on the same bars. The
reader can hover over a point and read its exact value. The reader can press play and watch 24
months move.

I built this pack for three kinds of reader. The first reader is a store owner who wants to explore
sales numbers. The second reader is a learner who wants one clear Plotly pattern at a time, in a
file that runs on its own. The third reader is me. I wanted a tested base of interactive chart
patterns that I can reuse in larger dashboard and forecasting work.

The pack also has a written side. `outputs/findings.md` explains what each technique shows.
`outputs/summary.json` holds every headline number in machine-readable form. `src/checks.py`
recomputes every headline number from the raw CSV files and compares it against the outputs. The
check count is 218 passing checks, with 0 failures.

## 2. Business problem

A static chart answers one question. It shows the view its maker chose. The reader cannot ask the
next question without going back to the analyst. A store owner usually has a next question. The
owner sees a revenue line and asks about one year only. The owner sees category bars and asks about
units instead of revenue. The owner sees a total and asks which product sits inside it.

The business question behind this pack is simple. Can the owner explore the numbers directly,
instead of only looking at them? Can the owner zoom, switch metrics, and follow the story as it
moves?

I broke that question into smaller questions. One chart answers each smaller question.

- Is the business really growing, month by month?
- Which category carries the shop?
- Does the answer change when I look at units or share instead of revenue?
- How big is each month, and what is each month made of?
- Does ad spend move with revenue, and how tightly?
- Where is the money concentrated, by category and then by product?
- Which month and category cell breaks the normal pattern?
- How steady is each sales channel, month to month?
- Do revenue and units move together?
- Does any category take over the shop across 24 months?
- What does the whole shop look like on one page?

There is a second problem behind the first one. Interactive charts are easy to build badly. A
dropdown can switch the bars but leave the wrong axis title. A second axis can make two lines look
related when they are not. An animation can look impressive and teach nothing. So this pack also
teaches judgement. Each technique comes with a plain note on what it shows and what it does not
prove.

## 3. What it delivers

The pack delivers 10 interactive HTML charts. It delivers one findings write-up. It delivers one
summary file with every headline number. It delivers three SAMPLE data files and the code that
rebuilds all of it from scratch. It delivers a checks script that proves the numbers agree.

These are the verified headline numbers. I recomputed each one from the raw CSV files.

| Measure | Value |
|---|---|
| Months covered | 24 (Jan 2024 to Dec 2025) |
| Total revenue | PKR 124,817,600 |
| Total ad spend | PKR 7,034,000 |
| Average month | PKR 5,200,733.33 |
| Median month | PKR 5,060,150 |
| Revenue in 2024 | PKR 62,988,700 |
| Revenue in 2025 | PKR 61,828,900 |
| Change from 2024 to 2025 | PKR 1,159,800 lower, which is 1.84% lower |
| Peak month | Apr 2025, PKR 6,837,700 |
| Worst month | May 2024, PKR 3,784,000 |
| Total units (derived, not counted) | 8,275 |
| Top category | Mobiles, PKR 47,304,100 (37.90% of revenue) |
| Top product | Smartphones, PKR 38,789,600 (31.08% of revenue) |
| Top channel | In-Store, PKR 64,910,900 (52.00% of revenue) |
| Top city | Lahore, PKR 42,833,600 (34.32% of revenue) |
| Ad spend and revenue correlation | r = 0.8624 |
| OLS trendline fit | R-squared = 0.7437 |
| Checks | 218 passing, 0 failures |

The grand total reconciles exactly with my Mini #12 project. Mini #12 studied the same fictional
shop over the same 24 months. I copied the 24 monthly revenue totals from Mini #12 into this pack. I
also copied the 24 monthly ad spend values. The checks script re-verifies all 24 months to the
rupee. So my projects agree with each other on the headline number. That agreement is deliberate. It
is not a coincidence.

The main findings are these. Revenue has no clean upward trend. The second year came in slightly
below the first year. Mobiles is the largest category in every one of the 24 months. Smartphones
alone is 31.08% of all revenue. That is a concentration risk in one product line. In-Store is just
over half of revenue. Lahore is just over one third of revenue. Ad spend and revenue move together
strongly in this SAMPLE data. That is association in 24 monthly points. It is not proof that more ad
spend causes more revenue. Accessories is only 9.92% of revenue but 68.33% of units. Cheap items
drive the unit count. Expensive items drive the revenue. No category has a special month of its own.
The whole shop rises and falls together.

## 4. Data

All data in this project is SAMPLE data. Every data file name carries the word SAMPLE. The shop, the
sales, and the findings are invented for teaching. No real customer, order, or business record sits
in this repository.

There are three data files. They live in `data/raw/`. `data/README.md` is the data dictionary for
all three files.

### 4.1 Sales file

`data/raw/sales_monthly_SAMPLE.csv` has 864 data rows plus a header. The grain is one row per month,
product, and channel. That is 24 months x 12 products x 3 channels, which is 864 rows. The period is
Jan 2024 to Dec 2025. The months are consecutive, with no gaps.

The columns are `month`, `category`, `product`, `channel`, `units`, and `revenue_pkr`. The `month`
column uses the `yyyy-mm` format. The `units` column is a count of units for that product and
channel in that month. The `revenue_pkr` column is revenue in Pakistani rupees. Every revenue value
is a whole multiple of PKR 100. That is because I allocate revenue in PKR 100 units, as explained in
section 7. Every row has positive revenue and positive units. Row revenue runs from PKR 12,900 to
PKR 1,199,500. Row units run from 1 to 92.

There are 5 categories. They are Mobiles, Laptops, TVs, Home Appliances, and Accessories. There are
12 products inside those categories. Mobiles holds Smartphones and Feature Phones. Laptops holds
Gaming Laptops and Business Laptops. TVs holds Smart TVs and LED TVs. Home Appliances holds
Refrigerators, Air Conditioners, and Washing Machines. Accessories holds Headphones, Chargers &
Cables, and Phone Cases. There are 3 channels. They are In-Store, Online, and WhatsApp.

### 4.2 City file

`data/raw/monthly_city_SAMPLE.csv` has 120 data rows plus a header. The grain is one row per month
and city. That is 24 months x 5 cities, which is 120 rows. The columns are `month`, `city`, and
`revenue_pkr`. The cities are Lahore, Karachi, Islamabad, Rawalpindi, and Faisalabad. This file
splits the same monthly revenue totals by city. Each month in this file sums to the same total as
the sales file. The checks script proves that for all 24 months. Every revenue value here is also a
whole multiple of PKR 100.

### 4.3 Ad spend file

`data/raw/monthly_ad_spend_SAMPLE.csv` has 24 data rows plus a header. The grain is one row per
month. The columns are `month` and `ad_spend_pkr`. Monthly ad spend runs from PKR 187,000 in Jun
2025 to PKR 445,000 in Apr 2025. The average month of ad spend is PKR 293,083.33. Total ad spend is
PKR 7,034,000. That total is 5.64% of total revenue. These 24 values are identical to the ad spend
column in Mini #12.

### 4.4 How the SAMPLE data was made

`src/generate_data.py` makes all three files. It uses seed 27, so it is fully deterministic. Running
it again reproduces every file byte for byte. The checks script proves that by re-running the
generator into a temporary folder and comparing the bytes.

The generator starts from the 24 monthly revenue totals copied from Mini #12. It splits each month
across categories, products, and channels. It splits the same month across cities in the second
file. The base category shares are Mobiles 38%, Laptops 22%, TVs 16%, Home Appliances 14%, and
Accessories 10%. The base channel shares are In-Store 52%, Online 33%, and WhatsApp 15%. The base
city shares are Lahore 34%, Karachi 27%, Islamabad 16%, Rawalpindi 13%, and Faisalabad 10%. Each
month, the generator jitters those shares a little. Category shares jitter with a standard deviation
of 8% of the share. Channel and city shares jitter with a standard deviation of 5%. Product shares
inside a category stay fixed. For example, Smartphones is always 82% of Mobiles revenue, and Feature
Phones is always 18%.

Units are derived, not counted. For each row, units equals revenue divided by a fixed product price,
rounded, with a minimum of 1. The fixed prices run from PKR 1,200 for Phone Cases to PKR 185,000 for
Gaming Laptops. Smartphones use a price of PKR 42,000. Because of the rounding, units times price is
close to revenue but not exactly equal to it. This is why total units here are 8,275, while Mini #12
has 14,649 units. Mini #12 modelled units on their own driver. This pack derives units from revenue.
Revenue reconciles exactly between the two projects. Units do not, and I say so plainly in the
README and the data dictionary.

## 5. Architecture / pipeline

The pipeline has four stages. The stages are generate, build, check, and read. There is no database
server and no web server. The whole system is three Python scripts, three CSV files, and the output
files.

Stage one is generation. `src/generate_data.py` writes the three SAMPLE CSV files into `data/raw/`.
It needs only the Python standard library. It accepts an optional `--out-dir` argument. The checks
script uses that argument to test determinism without touching the real data files.

Stage two is the build. `src/build_charts.py` reads the three CSV files with pandas. It builds the
shared summary tables once, in a `load()` function. Those tables are monthly revenue and units,
category by month, category totals, channel by month, channel totals, city totals, and product
totals. Then one function per technique builds one chart. Each chart function writes one HTML file
into `outputs/`. The build also writes `outputs/summary.json` and `outputs/findings.md`. The
findings text is a template inside the build script. The headline numbers are filled into that
template from the computed summary, so the write-up cannot drift from the data on those numbers.

Stage three is checking. `src/checks.py` reads the raw CSV files with the standard library only. It
uses no pandas and no Plotly. That is a deliberate design choice. The checker shares no code path
with the builder, so a builder bug cannot hide inside the checker. It recomputes the totals, shares,
peak and worst months, and the correlation and trendline fit with plain arithmetic. It then compares
those values against `summary.json`, the README, the findings file, and the 10 HTML files. It exits
with code 0 when all 218 checks pass.

Stage four is reading. The reader opens an HTML file in a browser. Plotly runs inside the file
itself. Hover text, the range slider, the dropdown, and the animation all work offline. Nothing is
fetched from a network.

The dependencies are pinned in `requirements.txt`. They are plotly 5.24.1, pandas 2.2.3, and numpy
1.26.4. I verified the build on Python 3.12. The generator and the checks script need no third-party
packages at all. Only the chart builder needs the three pinned packages.

One design point matters for reuse. The builder does not silently drop new groups. It keeps a
preferred display order for categories, channels, and cities. Then it extends that order with any
group actually present in the data. So a new category in the CSV still gets charted. It is not
removed by a fixed reindex.

## 6. Database design

This project has no database. I made that choice on purpose. The data is three small, flat CSV
files. The largest file has 864 rows. A database would add setup cost and teach nothing about
Plotly. The teaching goal is the chart techniques, not storage.

Instead of tables, the project has three flat files with clear grain. The sales file is the fact-
style file. Its grain is month x product x channel. Category sits on each row as an attribute of the
product. The city file is a second view of the same monthly totals. Its grain is month x city. The
ad spend file is a monthly series. Its grain is one row per month.

The join key across all three files is `month`. The builder groups the sales file by month to get
monthly revenue and units. It then left-joins the ad spend file onto that monthly table by month. A
left join means a month with sales but no ad spend row yet stays in the monthly table. The scatter
chart then drops months with no ad spend value before it fits the trendline. That stops a missing
value from poisoning the fit.

The summary tables inside the builder act like small star-schema aggregates. Category by month is a
24 x 5 pivot. Channel by month is a 24 x 3 pivot. Product totals group by category and product,
which gives 12 rows. City totals group the city file by city, which gives 5 rows. Missing
combinations in the pivots are filled with 0. In this SAMPLE data there are no missing combinations,
because every product and channel appears in every month.

There are no primary keys or foreign keys to enforce, because there is no database engine. The
checks script plays that role instead. It asserts the exact row counts, the exact column lists, the
exact set of months, categories, channels, cities, and products. It asserts that every revenue value
is positive and a whole PKR 100. It asserts that the sales file and the city file agree on every
monthly total. That is the integrity layer for this project.

## 7. Transformation & analysis logic

### 7.1 Splitting a month exactly

The generator must split each monthly total into parts that sum back to the exact total. Plain
rounding would lose or gain a few rupees. So I used largest-remainder allocation in PKR 100 units.
The method works like this. I divide the monthly total by 100 to get a count of PKR 100 units. I
multiply that count by each weight to get a raw share. I take the floor of each raw share. The
leftover units go, one each, to the parts with the largest fractional remainders. Ties break toward
the larger weight. Then I multiply back by 100. The parts sum to the monthly total exactly, to the
rupee. That is why the grand total is exactly PKR 124,817,600 and not a rounded neighbour.

The weights themselves are products of shares. For a sales row, the weight is the jittered category
share, times the fixed product share inside the category, times the jittered channel share. For a
city row, the weight is the jittered city share. Jitter multiplies each base share by a random
factor near 1. The factor is drawn from a normal distribution with mean 1. It is floored at 0.05 so
a share can never go negative or vanish. After jitter, the shares are renormalised so they sum to 1
again.

### 7.2 Monthly series and the moving average

The builder groups sales by month and sums revenue and units. That gives the 24-point monthly series
behind charts 1, 3, 8, and 10. Chart 1 also draws a 3-month moving average. Each point is the mean
of that month and the two months before it. The first two months have no moving-average value,
because the window is not full yet. The moving average peaks at PKR 5,955,133.33 in Oct 2024. It
ends at PKR 4,939,100 in Dec 2025. That flat-to-falling average is the honest trend picture. There
is no steady growth story in this data.

### 7.3 Shares and the dropdown metrics

Chart 2 carries three metrics on the same grouped bars. The first metric is category revenue by
month. The second metric is category units by month. The third metric is category share of the
month, in percent. Share is category revenue divided by that month's total revenue, times 100. The
chart builds 15 bar traces, which is 3 metrics x 5 categories. Only the first metric's 5 traces
start visible. The dropdown buttons flip trace visibility and update the y-axis title. One chart
therefore answers three questions. Revenue says Mobiles dominates. Units say Accessories dominates,
with 5,654 of 8,275 units, which is 68.33%. Share says the mix barely moves month to month.

### 7.4 Correlation and the OLS trendline

Chart 4 plots monthly ad spend against monthly revenue. Each dot is one month, labelled with its
month. The trendline is an ordinary least squares line. I fit it in the script with `numpy.polyfit`.
I avoided Plotly's built-in trendline on purpose. The built-in trendline needs the statsmodels
package. Fitting the line myself keeps the dependency list short. It also means I know exactly what
the line is made of.

The fitted line has a slope of about 10.55. In plain words, one extra rupee of ad spend sits next to
about PKR 10.55 of revenue in this SAMPLE data. The intercept is about PKR 2,109,508. The
correlation r is 0.8624. The R-squared is 0.7437, so the line accounts for about 74.37% of the
variation in monthly revenue in this sample. The checks script recomputes r and R-squared with plain
arithmetic and no numpy. Both routes agree to the four decimal places I publish. I state the limit
wherever I state the number. With 24 points, this is association, not proof of cause.

### 7.5 Concentration, distribution, and the other views

Chart 5 is a sunburst. The inner ring is category revenue. The outer ring is product revenue inside
each category. Hover text shows the value and the percent of the parent category. Smartphones is
82.00% of Mobiles and 31.08% of all revenue. That single slice is the concentration finding.

Chart 6 is a heatmap of month by category. That is 24 rows and 5 columns, so 120 cells. The
brightest cell is Mobiles in Apr 2025, at PKR 2,731,600. The smallest cell is Accessories in Feb
2025, at PKR 351,200. No category owns a bright month of its own. Every category peaks in a month
when the whole shop is strong. Mobiles, TVs, and Accessories peak in Apr 2025. Laptops peaks in Jan
2025, at PKR 1,429,500. Home Appliances peaks in Oct 2024, at PKR 1,100,300.

Chart 7 is a box plot of monthly revenue by channel. Each box summarises 24 monthly values. All 24
points are drawn beside each box, with jitter. In-Store monthly revenue runs from PKR 1,980,300 to
PKR 3,661,500. Its median month is PKR 2,643,500. Online runs from PKR 1,251,000 to PKR 2,181,500.
Its median month is PKR 1,674,000. WhatsApp runs from PKR 552,700 to PKR 994,700. Its median month
is PKR 732,200. In-Store has the highest median and the widest spread. WhatsApp is the smallest
channel and the steadiest in absolute rupees.

Chart 8 puts revenue bars and a units line on two axes. Monthly units run from 241 in May 2024 to
523 in Apr 2025. Those are also the worst and peak revenue months. So the two series do move in the
same broad direction at monthly level. The real lesson of the chart is scale and mix. A month can
earn more from a few expensive items than from many cheap ones. The category split proves that point
clearly. Accessories is 68.33% of units and 9.92% of revenue. Laptops is 2.30% of units and 21.99%
of revenue.

Chart 9 animates category revenue across the 24 months. Each frame is one month. The x-axis range is
fixed across frames, at 1.08 times the largest category-month value. A fixed range matters. Without
it, the axis would rescale every frame and the bars would look stable even when values move. Mobiles
leads in all 24 frames. The animation confirms a stable mix. It discovers nothing the stacked area
does not already show.

Chart 10 combines four views in a 2x2 subplot grid. The panels are the monthly revenue line, total
revenue by category, revenue share by channel as a pie, and total revenue by city. It is the one-
page summary of the pack.

### 7.6 Category, channel, city, and product totals

These totals sit behind charts 2, 3, 5, 6, 9, and 10. I list them here so every chart value can be
traced.

| Category | Revenue (PKR) | Share | Units | Unit share |
|---|---|---|---|---|
| Mobiles | 47,304,100 | 37.90% | 1,870 | 22.60% |
| Laptops | 27,450,300 | 21.99% | 190 | 2.30% |
| TVs | 20,443,400 | 16.38% | 273 | 3.30% |
| Home Appliances | 17,241,600 | 13.81% | 288 | 3.48% |
| Accessories | 12,378,200 | 9.92% | 5,654 | 68.33% |

| Channel | Revenue (PKR) | Share | Units |
|---|---|---|---|
| In-Store | 64,910,900 | 52.00% | 4,275 |
| Online | 41,223,100 | 33.03% | 2,706 |
| WhatsApp | 18,683,600 | 14.97% | 1,294 |

| City | Revenue (PKR) | Share |
|---|---|---|
| Lahore | 42,833,600 | 34.32% |
| Karachi | 33,142,100 | 26.55% |
| Islamabad | 20,233,700 | 16.21% |
| Rawalpindi | 15,962,900 | 12.79% |
| Faisalabad | 12,645,300 | 10.13% |

| Product | Category | Revenue (PKR) | Share of all revenue |
|---|---|---|---|
| Smartphones | Mobiles | 38,789,600 | 31.08% |
| Gaming Laptops | Laptops | 15,098,000 | 12.10% |
| Smart TVs | TVs | 13,901,400 | 11.14% |
| Business Laptops | Laptops | 12,352,300 | 9.90% |
| Feature Phones | Mobiles | 8,514,500 | 6.82% |
| Refrigerators | Home Appliances | 6,551,800 | 5.25% |
| LED TVs | TVs | 6,542,000 | 5.24% |
| Air Conditioners | Home Appliances | 5,862,000 | 4.70% |
| Headphones | Accessories | 5,199,100 | 4.17% |
| Washing Machines | Home Appliances | 4,827,800 | 3.87% |
| Chargers & Cables | Accessories | 4,084,500 | 3.27% |
| Phone Cases | Accessories | 3,094,600 | 2.48% |

Category shares sum to 100%. Channel shares sum to 100%. City shares sum to 100%. The checks script
asserts each of those sums.

## 8. Outputs

The `outputs/` folder holds 12 files. Ten are HTML charts. One is the findings write-up. One is the
summary numbers file.

Each HTML file embeds the Plotly library. Each file is about 4.6 MB. The smallest is chart 8 at
4,567,953 bytes. The largest is chart 9 at 4,623,838 bytes. The 10 files total 45,746,667 bytes.
That size is the price of opening offline anywhere. Every chart carries the same footer. The footer
says the data is SAMPLE data for a fictional shop and is not real sales. Every chart uses the clean
white Plotly template. Titles are set at font size 16.

The 10 charts are these.

1. `chart_01_monthly_line_rangeslider.html` shows monthly revenue as a line with markers, plus the
  dashed 3-month moving average. A range slider under the axis zooms into any month window.
2. `chart_02_grouped_bar_dropdown.html` shows grouped bars by category for each month. A dropdown
  switches between revenue, units, and share of month.
3. `chart_03_stacked_area.html` stacks category revenue into one area per month. The top edge is the
  monthly total. Each band is one category.
4. `chart_04_scatter_adspend_trendline.html` plots ad spend against revenue for 24 months. Each dot
  is labelled with its month. A dashed OLS trendline runs through the dots. The title carries the
  correlation, and the legend carries the R-squared.
5. `chart_05_sunburst_category_product.html` shows category rings with product slices inside them.
  Hover text gives the value and the percent of the parent category.
6. `chart_06_heatmap_month_category.html` shows the 120 month and category cells as a blue heatmap.
  Hover text gives the month, category, and exact value.
7. `chart_07_boxplot_channel.html` shows one box per channel for monthly revenue. All 24 monthly
  points are drawn beside each box.
8. `chart_08_dual_axis_line_bar.html` shows monthly revenue as bars on the left axis. Monthly units
  run as a red line on the right axis.
9. `chart_09_animated_bar_race.html` animates horizontal category bars through the 24 months. The
  reader presses play and watches the mix hold steady.
10. `chart_10_dashboard_combo.html` combines the monthly line, category totals, channel pie, and
  city bars on one page.

`outputs/findings.md` is the teaching write-up. It lists the headline numbers in a table. It
explains what each of the 10 techniques shows. It gives a short recommendation section, written as
if the shop were real. It ends with what the pack does not do. The builder regenerates this file
from a template each run. The numbers inside it are filled from the computed summary.

`outputs/summary.json` holds the headline numbers as data. It has the grand total, ad spend total,
month count and range, average month, peak and worst months, total units, top category, channel,
city, and product with their values and shares, the full share breakdowns, the correlation and
R-squared, and revenue by year. Other tools can read this file without parsing any chart.

There is no static image export. Plotly needs an extra tool such as kaleido or a headless browser to
export PNG files. I did not bundle either one. The deliverable is the interactive HTML. A screenshot
can be taken from any browser if a still image is needed.

## 9. Data-quality checks

`src/checks.py` is the quality gate for this project. I run it with `python3 src/checks.py`. It
prints the check count and exits with code 0 on success. The current result is 218 checks and 0
failures. I verified that result on the project as it stands. I also verified it on a clean copy,
rebuilt from scratch. The clean-copy run is described at the end of this section.

The checker uses only the Python standard library. It reads the CSV files with the `csv` module. It
recomputes the correlation and trendline with plain arithmetic. It shares no aggregation code with
the builder. That independence is the point. If the builder and the checker shared a bug, the checks
would pass on wrong numbers.

The 218 checks fall into these groups.

- Project files, 19 checks. The README, requirements, `.gitignore`, LICENSE, data dictionary, three
  scripts, summary, and findings files must exist. The LICENSE must be 270 bytes and start with my
  copyright line. The requirements file must pin plotly 5.24.1, pandas 2.2.3, and numpy 1.26.4. It
  must not pin matplotlib, which this project does not need. The `.gitignore` must exclude database
  files and Python caches.
- Raw CSV shape and schema, 14 checks. Row counts must be 864 sales rows, 120 city rows, and 24 ad
  spend rows. Column lists must match exactly. Months must be exactly Jan 2024 to Dec 2025,
  consecutive. The category, channel, and city sets must match the expected values. There must be
  exactly 12 products. Every sales row must have positive revenue and units. Every revenue value in
  the sales and city files must be a whole PKR 100.
- Reconciliation with Mini #12, 74 checks. Each of the 24 monthly totals from the sales file must
  equal the Mini #12 value to the rupee. The grand total must equal PKR 124,817,600. Each of the 24
  monthly totals from the city file must equal the same value. Each of the 24 ad spend values must
  match Mini #12. Total ad spend must equal PKR 7,034,000.
- Shares and leaders, 9 checks. Category totals must sum to the grand total. Category, channel, and
  city shares must each sum to 100%. Product totals must sum to the grand total. The top category
  must be Mobiles. The top channel must be In-Store. The top city must be Lahore. The top product
  must be Smartphones.
- Summary file recomputed from scratch, 21 checks. Every value in `summary.json` is compared against
  a fresh recomputation from the CSV files. That covers totals, average month, peak and worst months
  and values, total units, the four leaders and their values, revenue by year, and the correlation
  and R-squared to four decimal places.
- HTML charts, 67 checks. Each of the 10 files must exist. Each must be over 1 MB, which proves the
  Plotly library is embedded and the file is self-contained. Each must contain the Plotly library, a
  closing HTML tag, and the SAMPLE footer. Then 17 further checks confirm each chart carries data it
  was built from. For example, chart 1 must contain the Jan 2024 and Apr 2025 monthly revenue
  values, and it must contain the range slider control. Chart 2 must contain the dropdown control.
  Chart 5 must contain the Mobiles and Smartphones totals. Chart 9 must contain animation frames.
  Chart 10 must contain the Laptops, Lahore, and Online totals.
- README and findings agreement, 7 checks. The README must state the grand total and the top
  category, channel, and city with their values. The findings file must state the grand total and
  name the top category. The README must state the ad spend correlation.
- Generator determinism, 4 checks. The generator is re-run into a temporary folder. It must exit
  cleanly. All three regenerated CSV files must be byte-identical to the committed files.
- Final consistency, 3 checks. The summary month count must equal the number of distinct months in
  the sales data. The README must carry a passing-check count. That claimed count must equal the
  number of checks actually run, including that final check itself. So the 218 in the README is
  proven by the run, not typed from memory.

Adding this documentation file does not break any check. No check counts files in the project root.
No check lists the root folder. The count stays at 218 with this file present. I re-ran the checks
after adding this file and confirmed 218 passing with 0 failures.

For the clean-copy test, I copied the project to a fresh folder. I deleted the three CSV files and
every output file. I regenerated the data, rebuilt the charts, and ran the checks. The result was
again 218 checks and 0 failures. The three CSV files, `summary.json`, and `findings.md` came back
byte-identical to the committed versions. The 10 HTML files came back at exactly the same byte
sizes. Their bytes differ only in the random element ID that Plotly writes into each file. That ID
changes on every build by design. It does not change the chart, the data, or the size.

I ran that clean rebuild with the pinned versions from `requirements.txt`. That is Python 3.12.3,
plotly 5.24.1, pandas 2.2.3, and numpy 1.26.4. I also ran the checks with the system Python, which
has older pandas and Plotly versions. The checks still passed there, because the checker needs only
the standard library. Rebuilding charts with an older Plotly gives smaller HTML files, because the
embedded library is smaller. The numbers and the checks are unaffected.

## 10. How to run / reproduce

These steps work from a fresh clone of the repository.

1. Install the dependencies with `pip install -r requirements.txt`. This installs the pinned plotly,
  pandas, and numpy versions.
2. Open any file in `outputs/` in a browser. That is the deliverable. No server or internet
  connection is needed. Read `outputs/findings.md` for the teaching write-up.
3. To rebuild everything, run `python3 src/generate_data.py`, then `python3 src/build_charts.py`.
  The first command regenerates the SAMPLE CSV files. The second command rebuilds the 10 charts,
  `summary.json`, and `findings.md`.
4. To verify everything, run `python3 src/checks.py`. It should print 218 checks, 0 failures, and
  ALL CHECKS PASSED.
5. To practise on your own data, replace the three CSV files in `data/raw/` with your own files
  using the same columns, then re-run step 3's chart builder and step 4's checks only. Do not re-run
  the data generator on your own data. It regenerates the SAMPLE data and would overwrite your
  files. Note that the checks pin the SAMPLE numbers, so they will fail on different data by design.
  The limits section explains which parts assume this SAMPLE shape.

## 11. Results

The monthly revenue series is the spine of the pack. These are the 24 monthly totals, with monthly
units and ad spend.

| Month | Revenue (PKR) | Units | Ad spend (PKR) |
|---|---|---|---|
| 2024-01 | 5,029,600 | 373 | 259,000 |
| 2024-02 | 6,580,100 | 478 | 381,000 |
| 2024-03 | 4,844,800 | 336 | 276,000 |
| 2024-04 | 5,365,700 | 343 | 303,000 |
| 2024-05 | 3,784,000 | 241 | 218,000 |
| 2024-06 | 4,790,000 | 320 | 292,000 |
| 2024-07 | 5,964,400 | 371 | 313,000 |
| 2024-08 | 5,987,300 | 387 | 375,000 |
| 2024-09 | 5,430,000 | 350 | 368,000 |
| 2024-10 | 6,448,100 | 394 | 408,000 |
| 2024-11 | 4,564,000 | 309 | 225,000 |
| 2024-12 | 4,200,700 | 269 | 204,000 |
| 2025-01 | 6,123,600 | 414 | 314,000 |
| 2025-02 | 4,126,200 | 250 | 262,000 |
| 2025-03 | 5,090,700 | 332 | 310,000 |
| 2025-04 | 6,837,700 | 523 | 445,000 |
| 2025-05 | 4,750,100 | 341 | 259,000 |
| 2025-06 | 4,307,300 | 274 | 187,000 |
| 2025-07 | 5,734,100 | 335 | 284,000 |
| 2025-08 | 5,204,300 | 307 | 221,000 |
| 2025-09 | 4,837,600 | 330 | 255,000 |
| 2025-10 | 5,265,300 | 358 | 326,000 |
| 2025-11 | 4,926,900 | 325 | 299,000 |
| 2025-12 | 4,625,100 | 315 | 250,000 |

The verified totals behind the table are revenue PKR 124,817,600, units 8,275, and ad spend PKR
7,034,000.

The results, technique by technique, are these.

The line chart shows a bouncing series with no clean trend. Revenue moves between PKR 3,784,000 and
PKR 6,837,700. The 3-month average stays in a narrow band and ends lower than its peak. The range
slider lets the reader isolate 2024 or 2025 and see that the second year is slightly weaker. 2025
revenue is PKR 61,828,900 against PKR 62,988,700 in 2024. That is 1.84% lower.

The grouped bar chart shows that the metric changes the story. By revenue, Mobiles leads with
37.90%. By units, Accessories leads with 68.33% of all units. By share of month, the mix is steady.
Mobiles share of a month runs from 34.63% to 43.07%. Accessories share runs from 8.22% to 12.01%.

The stacked area shows the same steady mix over time. The total rises and falls. The bands keep
their proportions. Mobiles is always the thickest band.

The scatter shows ad spend and revenue moving together. The correlation is 0.8624 and the R-squared
is 0.7437. The peak revenue month, Apr 2025, is also the peak ad spend month, at PKR 445,000. The
honest reading stays the same. This is a planted relationship in SAMPLE data with 24 points. It
shows the technique. It does not prove that spending more causes revenue.

The sunburst shows concentration. Smartphones is PKR 38,789,600, which is 31.08% of all revenue. The
next product, Gaming Laptops, is 12.10%. One product line carries nearly a third of the shop. If
this were a real shop, that would be the first risk to study. The next question would be margin by
product, not revenue alone.

The heatmap shows no exception cell. The brightest cells are Mobiles in the big months. Every
category rises and falls with the shop. There is no hidden seasonal category to chase in this data.
A heatmap is the fastest way to spot a cell that breaks the pattern. Here, none does. That absence
is the finding.

The box plot shows channel spread, not just channel totals. In-Store has the highest median month,
PKR 2,643,500. It also has the widest range, from PKR 1,980,300 to PKR 3,661,500. WhatsApp has the
lowest median month, PKR 732,200. Its range is PKR 552,700 to PKR 994,700. WhatsApp is 14.97% of
revenue. It is the smallest channel and the steadiest in absolute rupees.

The dual-axis chart shows revenue and units on separate scales. The category split is where the two
stories split. Expensive categories earn the revenue with few units. Cheap categories supply the
units with little revenue. Laptops earns 21.99% of revenue from 190 units. Accessories earns 9.92%
of revenue from 5,654 units.

The animated bar race confirms the stable mix in motion. Mobiles leads in all 24 frames. No category
takes over. The animation is a presentation device here, not an analysis tool.

The dashboard combo puts the whole shop on one page. The summary in one line is this. Flat total,
Mobiles-led, In-Store-led, and Lahore-led.

If this were a real shop, my recommendations would be these. Do not chase growth that is not there.
Find out why the second year slipped before celebrating the peak month. Treat Smartphones as a
concentration risk and study its margin. Test a small push on WhatsApp, the smallest and steadiest
channel. Do not raise ad spend on correlation alone. Check what else moves with spend first, such as
footfall and discount.

## 12. Limitations & honest notes

The data is SAMPLE data. The shop is fictional. The findings describe invented numbers. The value of
the pack is the 10 tested Plotly patterns and the checking method. Anyone who quotes these numbers
as real business results is misusing the pack.

Units are derived from revenue with fixed prices. They are not counted sales. Units times price does
not exactly equal revenue, because of rounding. Total units here, 8,275, do not match Mini #12
units, 14,649. Revenue matches exactly. I state this in the README, the data dictionary, and this
document.

There is no margin or profit anywhere in the pack. The data has revenue and ad spend only. There is
no cost of goods, rent, salary, or delivery cost. So no chart here can say whether the shop makes
money. There is also no forecasting in this pack. Forecasting belongs to my time-series and flagship
forecasting work.

The ad spend result needs care. 24 months is a small sample. The correlation is a planted
relationship in generated data. Spend, footfall, and discount can all move together in a real shop.
This pack shows how to draw and fit the trendline. It does not settle cause and effect.

Each HTML file is about 4.6 MB. The 10 files total about 45.7 MB. That is heavy for email or a slow
connection. It is the direct cost of embedding Plotly in every file. The benefit is that each file
works alone, offline, forever. A hosted dashboard would share one library copy instead. That is a
different deliverable with different trade-offs.

There is no static image export. Readers who need a PNG for a slide must screenshot the chart. I did
not bundle the extra export tooling.

Some text in the findings template is written for this SAMPLE story. The headline numbers are filled
in from the computed summary. But a few sentences state sample-specific values directly. Examples
are the 1.8% year fall, the WhatsApp share rounded to 15.0% against the computed 14.97%, and the
claim that Mobiles leads in all 24 frames. Those sentences are true for this data. They would need
editing if the data changed. The same applies to chart titles that mention 24 months. The summary
also splits revenue into fixed 2024 and 2025 fields. A different period would need code changes in
those places. The chart builder itself does extend to new categories, channels, and cities. But the
written layer assumes this shop and this period.

Chart 2 has a small labelling limit. The dropdown updates the bars and the y-axis title. The chart
title still says monthly revenue, even when units or share is selected. The axis title is correct in
each view. The main title is not. I note it here instead of hiding it.

The dual-axis chart needs careful reading. A second axis can make two series look more related than
they are, depending on scale. I warn about this trap in the README. The warning applies to this
pack's own chart as well. Read both axis labels before believing the picture.

The grouped bar chart is dense. It draws 5 category bars for each of 24 months. That is 120 bars in
one view. It works as an exploration tool with hover text. It is not a clean presentation chart at
small sizes.

The box plot draws every monthly point with jitter. Jitter spreads points sideways so they do not
hide each other. The exact sideways position of a point carries no meaning. Only its height matters.

Category colour is the only encoding in several charts. The stacked area, grouped bars, and bar race
rely on colour plus a legend. A reader who cannot separate those colours must use hover text. Direct
labels on the bands would help. I did not add them in this pack.

The checks pin the SAMPLE numbers exactly. That is right for proving this pack is correct. It also
means the checks fail on any other data by design. They are a proof for this deliverable, not a
general data validator. Two HTML checks are also simple by design. A file over 1 MB with the Plotly
library inside proves it is self-contained. Searching the file text for a data value proves the
value is present. Neither check proves the chart renders beautifully. I opened the charts in a
browser during the build to judge that part by eye.

Finally, the HTML files are not byte-stable across builds. Plotly writes a random element ID into
each file. Sizes and content stay the same. Bytes change in that ID. So I compare chart rebuilds by
size and by checks, not by file hash. The CSV files, summary, and findings are byte-stable.

## 13. File structure

Every file and folder in the repository is listed here, one line each.

- `README.md` — project overview, key numbers, techniques table, and run instructions.
- `DOCUMENTATION.md` — this full documentation file.
- `LICENSE` — my copyright notice; viewing only, no reuse without my written permission.
- `requirements.txt` — pinned plotly, pandas, and numpy versions.
- `.gitignore` — excludes Python caches, database files, and virtual environments.
- `data/` — the SAMPLE data folder.
- `data/README.md` — data dictionary, shares, prices, and known quirks.
- `data/raw/` — the three raw SAMPLE CSV files.
- `data/raw/sales_monthly_SAMPLE.csv` — 864 rows, month x product x channel, with units and revenue.
- `data/raw/monthly_city_SAMPLE.csv` — 120 rows, month x city revenue.
- `data/raw/monthly_ad_spend_SAMPLE.csv` — 24 rows, monthly ad spend.
- `src/` — the three Python scripts.
- `src/generate_data.py` — regenerates the SAMPLE CSV files, seed 27, deterministic.
- `src/build_charts.py` — builds the 10 Plotly charts, summary, and findings.
- `src/checks.py` — 218 standard-library checks that recompute every headline number.
- `outputs/` — the deliverables folder.
- `outputs/findings.md` — teaching write-up with headline numbers and per-technique findings.
- `outputs/summary.json` — every headline number in machine-readable form.
- `outputs/chart_01_monthly_line_rangeslider.html` — technique 1, line chart with range slider and
  3-month average.
- `outputs/chart_02_grouped_bar_dropdown.html` — technique 2, grouped bars with a metric dropdown.
- `outputs/chart_03_stacked_area.html` — technique 3, stacked area by category.
- `outputs/chart_04_scatter_adspend_trendline.html` — technique 4, scatter with OLS trendline.
- `outputs/chart_05_sunburst_category_product.html` — technique 5, sunburst from category to
  product.
- `outputs/chart_06_heatmap_month_category.html` — technique 6, month by category heatmap.
- `outputs/chart_07_boxplot_channel.html` — technique 7, box plot of monthly revenue by channel.
- `outputs/chart_08_dual_axis_line_bar.html` — technique 8, revenue bars with units on a second
  axis.
- `outputs/chart_09_animated_bar_race.html` — technique 9, animated category bar race over 24
  months.
- `outputs/chart_10_dashboard_combo.html` — technique 10, 2x2 subplot dashboard.

I built this pack to prove one skill clearly. I can turn monthly sales data into interactive charts
that a reader can explore alone, offline, with every number checked. The techniques are small on
purpose. Each one is a pattern I can lift into a larger dashboard without rewriting it.
