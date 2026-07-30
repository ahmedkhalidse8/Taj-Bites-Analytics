import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ============================================================
# PROJECT PATHS
# ============================================================

project_folder = Path(__file__).resolve().parent.parent

data_file = (
    project_folder
    / "processed_data"
    / "taj_bites_daily_summary_clean.csv"
)

output_folder = project_folder / "outputs"
chart_folder = output_folder / "charts"
table_folder = output_folder / "tables"

chart_folder.mkdir(parents=True, exist_ok=True)
table_folder.mkdir(parents=True, exist_ok=True)

# ============================================================
# LOAD DATA
# ============================================================

df = pd.read_csv(data_file)

df["date"] = pd.to_datetime(df["date"])

df["year"] = df["date"].dt.year
df["month_number"] = df["date"].dt.month
df["month_name"] = df["date"].dt.month_name()
df["day_name"] = df["date"].dt.day_name()

month_order = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

print("\n" + "=" * 75)
print("TAJ BITES FINAL BUSINESS ANALYSIS")
print("=" * 75)

print(f"\nRecords loaded: {len(df)}")
print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")

# ============================================================
# 1. OVERALL KPI SUMMARY
# ============================================================

total_sales = df["total_sales"].sum()
total_gross_profit = df["gross_profit"].sum()
total_fixed_cost = df["daily_fixed_cost"].sum()
total_net_profit = df["net_profit"].sum()

gross_margin = (
    total_gross_profit / total_sales * 100
)

net_margin = (
    total_net_profit / total_sales * 100
)

profitable_days = (
    df["net_profit"] > 0
).sum()

loss_days = (
    df["net_profit"] < 0
).sum()

profitability_rate = (
    profitable_days / len(df) * 100
)

kpi_summary = pd.DataFrame({
    "Metric": [
        "Total Sales",
        "Total Gross Profit",
        "Total Fixed Cost",
        "Total Net Profit",
        "Gross Profit Margin %",
        "Net Profit Margin %",
        "Average Daily Sales",
        "Average Daily Net Profit",
        "Profitable Days",
        "Loss-Making Days",
        "Profitable-Day Rate %"
    ],
    "Value": [
        total_sales,
        total_gross_profit,
        total_fixed_cost,
        total_net_profit,
        gross_margin,
        net_margin,
        df["total_sales"].mean(),
        df["net_profit"].mean(),
        profitable_days,
        loss_days,
        profitability_rate
    ]
})

kpi_summary.to_csv(
    table_folder / "kpi_summary.csv",
    index=False
)

print("\n1. OVERALL KPI SUMMARY")

print(f"Total Sales: Rs. {total_sales:,.2f}")
print(f"Total Gross Profit: Rs. {total_gross_profit:,.2f}")
print(f"Total Fixed Cost: Rs. {total_fixed_cost:,.2f}")
print(f"Total Net Profit: Rs. {total_net_profit:,.2f}")
print(f"Gross Profit Margin: {gross_margin:.2f}%")
print(f"Net Profit Margin: {net_margin:.2f}%")
print(f"Profitable Days: {profitable_days}")
print(f"Loss-Making Days: {loss_days}")
print(f"Profitable-Day Rate: {profitability_rate:.2f}%")

# ============================================================
# 2. MONTHLY PERFORMANCE
# ============================================================

monthly_summary = (
    df
    .groupby(
        ["year", "month_number", "month_name"],
        as_index=False
    )
    .agg(
        total_sales=(
            "total_sales",
            "sum"
        ),
        gross_profit=(
            "gross_profit",
            "sum"
        ),
        fixed_cost=(
            "daily_fixed_cost",
            "sum"
        ),
        net_profit=(
            "net_profit",
            "sum"
        ),
        days_recorded=(
            "date",
            "count"
        )
    )
)

monthly_summary = (
    monthly_summary
    .sort_values(
        ["year", "month_number"]
    )
)

monthly_summary["net_profit_margin"] = (
    monthly_summary["net_profit"]
    / monthly_summary["total_sales"]
    * 100
)

monthly_summary["sales_growth_percent"] = (
    monthly_summary["total_sales"]
    .pct_change()
    * 100
)

monthly_summary["net_profit_growth_percent"] = (
    monthly_summary["net_profit"]
    .pct_change()
    * 100
)

monthly_summary["month_label"] = (
    monthly_summary["month_name"]
    .str[:3]
    + " "
    + monthly_summary["year"].astype(str)
)

monthly_summary.to_csv(
    table_folder / "monthly_performance.csv",
    index=False
)

# ============================================================
# 3. PRODUCT CATEGORY PERFORMANCE
# ============================================================

category_data = [
    {
        "Category": "Main Food",
        "Sales": df["main_sales"].sum(),
        "Profit": df["main_profit"].sum()
    },
    {
        "Category": "Fries",
        "Sales": df["fries_sales"].sum(),
        "Profit": df["fries_profit"].sum()
    },
    {
        "Category": "Afghani Burger",
        "Sales": df["afghani_burger_sales"].sum(),
        "Profit": df["afghani_burger_profit"].sum()
    },
    {
        "Category": "Additional Food",
        "Sales": df["additional_food_sales"].sum(),
        "Profit": df["additional_food_profit"].sum()
    },
    {
        "Category": "Loaded Cheese Fries",
        "Sales": df["loaded_fries_sales"].sum(),
        "Profit": df["loaded_fries_profit"].sum()
    },
    {
        "Category": "Cold Drinks",
        "Sales": df["drinks_sales"].sum(),
        "Profit": df["drinks_profit"].sum()
    }
]

category_summary = pd.DataFrame(
    category_data
)

category_summary["Profit Margin %"] = (
    category_summary["Profit"]
    / category_summary["Sales"]
    * 100
)

category_summary["Sales Share %"] = (
    category_summary["Sales"]
    / category_summary["Sales"].sum()
    * 100
)

category_summary = (
    category_summary
    .sort_values(
        "Sales",
        ascending=False
    )
)

category_summary.to_csv(
    table_folder / "category_performance.csv",
    index=False
)

# Create a separate reliable category-profit table.
# Additional Food profit is excluded because its source values
# contain profit amounts greater than sales on many dates.

reliable_category_profit = (
    category_summary[
        category_summary["Category"]
        != "Additional Food"
    ]
    .copy()
)

reliable_category_profit.to_csv(
    table_folder
    / "reliable_category_profit.csv",
    index=False
)

# ============================================================
# 4. DAY-OF-WEEK PERFORMANCE
# ============================================================

day_summary = (
    df
    .groupby(
        "day_name",
        as_index=False
    )
    .agg(
        average_sales=(
            "total_sales",
            "mean"
        ),
        average_net_profit=(
            "net_profit",
            "mean"
        ),
        total_sales=(
            "total_sales",
            "sum"
        ),
        total_net_profit=(
            "net_profit",
            "sum"
        ),
        days_recorded=(
            "date",
            "count"
        )
    )
)

day_summary["day_name"] = pd.Categorical(
    day_summary["day_name"],
    categories=day_order,
    ordered=True
)

day_summary = (
    day_summary
    .sort_values("day_name")
)

day_summary.to_csv(
    table_folder
    / "day_of_week_performance.csv",
    index=False
)

# ============================================================
# 5. DAILY TREND
# ============================================================

df = (
    df
    .sort_values("date")
    .copy()
)

df["sales_7_day_average"] = (
    df["total_sales"]
    .rolling(
        window=7,
        min_periods=1
    )
    .mean()
)

df["profit_7_day_average"] = (
    df["net_profit"]
    .rolling(
        window=7,
        min_periods=1
    )
    .mean()
)

# ============================================================
# CHART 1: MONTHLY SALES
# ============================================================

plt.figure(figsize=(12, 6))

plt.bar(
    monthly_summary["month_label"],
    monthly_summary["total_sales"]
)

plt.title(
    "Taj Bites Monthly Sales"
)

plt.xlabel(
    "Month"
)

plt.ylabel(
    "Sales (Rs.)"
)

plt.xticks(
    rotation=45
)

plt.tight_layout()

plt.savefig(
    chart_folder
    / "01_monthly_sales.png",
    dpi=300
)

plt.close()

# ============================================================
# CHART 2: MONTHLY NET PROFIT
# ============================================================

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_summary["month_label"],
    monthly_summary["net_profit"],
    marker="o"
)

plt.axhline(
    y=0,
    linewidth=1
)

plt.title(
    "Taj Bites Monthly Net Profit"
)

plt.xlabel(
    "Month"
)

plt.ylabel(
    "Net Profit (Rs.)"
)

plt.xticks(
    rotation=45
)

plt.tight_layout()

plt.savefig(
    chart_folder
    / "02_monthly_net_profit.png",
    dpi=300
)

plt.close()

# ============================================================
# CHART 3: MONTHLY PROFIT MARGIN
# ============================================================

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_summary["month_label"],
    monthly_summary["net_profit_margin"],
    marker="o"
)

plt.axhline(
    y=net_margin,
    linestyle="--",
    label=(
        f"Overall Average: "
        f"{net_margin:.2f}%"
    )
)

plt.title(
    "Monthly Net Profit Margin"
)

plt.xlabel(
    "Month"
)

plt.ylabel(
    "Net Profit Margin (%)"
)

plt.xticks(
    rotation=45
)

plt.legend()

plt.tight_layout()

plt.savefig(
    chart_folder
    / "03_monthly_profit_margin.png",
    dpi=300
)

plt.close()

# ============================================================
# CHART 4: CATEGORY SALES
# ============================================================

category_sales_chart = (
    category_summary
    .sort_values(
        "Sales",
        ascending=True
    )
)

plt.figure(figsize=(10, 6))

plt.barh(
    category_sales_chart["Category"],
    category_sales_chart["Sales"]
)

plt.title(
    "Sales by Product Category"
)

plt.xlabel(
    "Sales (Rs.)"
)

plt.ylabel(
    "Product Category"
)

plt.tight_layout()

plt.savefig(
    chart_folder
    / "04_category_sales.png",
    dpi=300
)

plt.close()

# ============================================================
# CHART 5: RELIABLE CATEGORY PROFIT
# ============================================================

profit_chart = (
    reliable_category_profit
    .sort_values(
        "Profit",
        ascending=True
    )
)

plt.figure(figsize=(10, 6))

plt.barh(
    profit_chart["Category"],
    profit_chart["Profit"]
)

plt.title(
    "Profit by Product Category"
)

plt.xlabel(
    "Profit (Rs.)"
)

plt.ylabel(
    "Product Category"
)

plt.tight_layout()

plt.savefig(
    chart_folder
    / "05_category_profit.png",
    dpi=300
)

plt.close()

# ============================================================
# CHART 6: DAY-OF-WEEK SALES
# ============================================================

plt.figure(figsize=(11, 6))

plt.bar(
    day_summary["day_name"],
    day_summary["average_sales"]
)

plt.title(
    "Average Sales by Day of Week"
)

plt.xlabel(
    "Day"
)

plt.ylabel(
    "Average Sales (Rs.)"
)

plt.xticks(
    rotation=30
)

plt.tight_layout()

plt.savefig(
    chart_folder
    / "06_day_of_week_sales.png",
    dpi=300
)

plt.close()

# ============================================================
# CHART 7: DAY-OF-WEEK NET PROFIT
# ============================================================

plt.figure(figsize=(11, 6))

plt.bar(
    day_summary["day_name"],
    day_summary["average_net_profit"]
)

plt.title(
    "Average Net Profit by Day of Week"
)

plt.xlabel(
    "Day"
)

plt.ylabel(
    "Average Net Profit (Rs.)"
)

plt.xticks(
    rotation=30
)

plt.tight_layout()

plt.savefig(
    chart_folder
    / "07_day_of_week_profit.png",
    dpi=300
)

plt.close()

# ============================================================
# CHART 8: DAILY SALES TREND
# ============================================================

plt.figure(figsize=(13, 6))

plt.plot(
    df["date"],
    df["total_sales"],
    alpha=0.35,
    label="Daily Sales"
)

plt.plot(
    df["date"],
    df["sales_7_day_average"],
    linewidth=2,
    label="7-Day Average"
)

plt.title(
    "Daily Sales Trend"
)

plt.xlabel(
    "Date"
)

plt.ylabel(
    "Sales (Rs.)"
)

plt.legend()

plt.tight_layout()

plt.savefig(
    chart_folder
    / "08_daily_sales_trend.png",
    dpi=300
)

plt.close()

# ============================================================
# CHART 9: DAILY NET PROFIT TREND
# ============================================================

plt.figure(figsize=(13, 6))

plt.plot(
    df["date"],
    df["net_profit"],
    alpha=0.35,
    label="Daily Net Profit"
)

plt.plot(
    df["date"],
    df["profit_7_day_average"],
    linewidth=2,
    label="7-Day Average"
)

plt.axhline(
    y=0,
    linewidth=1
)

plt.title(
    "Daily Net Profit Trend"
)

plt.xlabel(
    "Date"
)

plt.ylabel(
    "Net Profit (Rs.)"
)

plt.legend()

plt.tight_layout()

plt.savefig(
    chart_folder
    / "09_daily_net_profit_trend.png",
    dpi=300
)

plt.close()

# ============================================================
# 6. BEST AND WORST MONTHS
# ============================================================

best_sales_month = (
    monthly_summary
    .loc[
        monthly_summary["total_sales"].idxmax()
    ]
)

worst_sales_month = (
    monthly_summary
    .loc[
        monthly_summary["total_sales"].idxmin()
    ]
)

best_profit_month = (
    monthly_summary
    .loc[
        monthly_summary["net_profit"].idxmax()
    ]
)

worst_profit_month = (
    monthly_summary
    .loc[
        monthly_summary["net_profit"].idxmin()
    ]
)

# ============================================================
# 7. CREATE BUSINESS INSIGHTS FILE
# ============================================================

best_sales_day = (
    df
    .loc[
        df["total_sales"].idxmax()
    ]
)

best_profit_day = (
    df
    .loc[
        df["net_profit"].idxmax()
    ]
)

worst_profit_day = (
    df
    .loc[
        df["net_profit"].idxmin()
    ]
)

best_sales_category = (
    category_summary
    .loc[
        category_summary["Sales"].idxmax()
    ]
)

best_profit_category = (
    reliable_category_profit
    .loc[
        reliable_category_profit["Profit"].idxmax()
    ]
)

best_sales_day_name = (
    day_summary
    .loc[
        day_summary["average_sales"].idxmax()
    ]
)

best_profit_day_name = (
    day_summary
    .loc[
        day_summary[
            "average_net_profit"
        ].idxmax()
    ]
)

insights = f"""
TAJ BITES BUSINESS ANALYSIS

DATASET
-------
Records: {len(df)}
Period: {df["date"].min().date()} to {df["date"].max().date()}

OVERALL PERFORMANCE
-------------------
Total Sales: Rs. {total_sales:,.2f}
Total Gross Profit: Rs. {total_gross_profit:,.2f}
Total Fixed Cost: Rs. {total_fixed_cost:,.2f}
Total Net Profit: Rs. {total_net_profit:,.2f}
Gross Profit Margin: {gross_margin:.2f}%
Net Profit Margin: {net_margin:.2f}%

PROFITABILITY
-------------
Profitable Days: {profitable_days}
Loss-Making Days: {loss_days}
Profitable-Day Rate: {profitability_rate:.2f}%

BEST PERFORMANCE
----------------
Best Sales Month:
{best_sales_month["month_name"]} {int(best_sales_month["year"])}
Sales: Rs. {best_sales_month["total_sales"]:,.2f}

Best Net Profit Month:
{best_profit_month["month_name"]} {int(best_profit_month["year"])}
Net Profit: Rs. {best_profit_month["net_profit"]:,.2f}

Best Sales Day:
{best_sales_day["date"].date()}
Sales: Rs. {best_sales_day["total_sales"]:,.2f}
Net Profit: Rs. {best_sales_day["net_profit"]:,.2f}

Best Net Profit Day:
{best_profit_day["date"].date()}
Net Profit: Rs. {best_profit_day["net_profit"]:,.2f}

BEST PRODUCT CATEGORY
---------------------
Largest Sales Category:
{best_sales_category["Category"]}
Sales: Rs. {best_sales_category["Sales"]:,.2f}

Largest Reliable Profit Category:
{best_profit_category["Category"]}
Profit: Rs. {best_profit_category["Profit"]:,.2f}

BEST DAYS OF THE WEEK
---------------------
Highest Average Sales:
{best_sales_day_name["day_name"]}
Average Sales: Rs. {best_sales_day_name["average_sales"]:,.2f}

Highest Average Net Profit:
{best_profit_day_name["day_name"]}
Average Net Profit: Rs. {best_profit_day_name["average_net_profit"]:,.2f}

DATA QUALITY NOTE
-----------------
Additional Food profit is excluded from category-profit comparisons.

The source data contains 32 Additional Food records where
reported profit is greater than reported sales. This creates an
unrealistic category profit margin of 1,433.84%.

Additional Food sales remain included in total sales analysis.

Fries contains one record on 2023-12-27 where reported profit
(Rs. 750) is greater than reported sales (Rs. 600).

The cleaned daily dataset remains unchanged so that the original
extracted values are preserved.
"""

insights_file = (
    output_folder
    / "business_insights.txt"
)

with open(
    insights_file,
    "w",
    encoding="utf-8"
) as file:

    file.write(
        insights.strip()
    )

# ============================================================
# FINAL OUTPUT
# ============================================================

print("\n" + "=" * 75)
print("FINAL ANALYSIS COMPLETE")
print("=" * 75)

print(
    f"\nCharts saved to:\n{chart_folder}"
)

print(
    f"\nTables saved to:\n{table_folder}"
)

print(
    f"\nBusiness insights saved to:\n{insights_file}"
)

print(
    "\nImportant data-quality note:"
)

print(
    "Additional Food profit was excluded from "
    "category-profit comparisons because its reported "
    "profit values are unreliable."
)

print(
    "\nThe cleaned source dataset was not changed."
)

print("\n" + "=" * 75)