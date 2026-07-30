from pathlib import Path

import pandas as pd


# ============================================================
# PATHS
# ============================================================

PROJECT_FOLDER = Path(
    r"D:\Project\Job\Taj-Bites-Analytics"
)

INPUT_FILE = (
    PROJECT_FOLDER
    / "processed_data"
    / "taj_bites_daily_summary_clean.csv"
)


# ============================================================
# LOAD DATA
# ============================================================

df = pd.read_csv(
    INPUT_FILE,
    parse_dates=["date"]
)


# ============================================================
# CREATE DATE COLUMNS
# ============================================================

df["year"] = (
    df["date"]
    .dt.year
)

df["month_number"] = (
    df["date"]
    .dt.month
)

df["month_name"] = (
    df["date"]
    .dt.month_name()
)

df["day_name"] = (
    df["date"]
    .dt.day_name()
)

df["day_of_week"] = (
    df["date"]
    .dt.dayofweek
)


# ============================================================
# HEADER
# ============================================================

print("\n" + "=" * 75)

print(
    "TAJ BITES EXPLORATORY DATA ANALYSIS"
)

print("=" * 75)


# ============================================================
# 1. OVERALL BUSINESS PERFORMANCE
# ============================================================

print(
    "\n1. OVERALL BUSINESS PERFORMANCE"
)

total_sales = (
    df["total_sales"]
    .sum()
)

total_gross_profit = (
    df["gross_profit"]
    .sum()
)

total_fixed_cost = (
    df["daily_fixed_cost"]
    .sum()
)

total_net_profit = (
    df["net_profit"]
    .sum()
)

gross_profit_margin = (
    total_gross_profit
    / total_sales
    * 100
)

net_profit_margin = (
    total_net_profit
    / total_sales
    * 100
)

print(
    f"Total Sales: Rs. "
    f"{total_sales:,.2f}"
)

print(
    f"Total Gross Profit: Rs. "
    f"{total_gross_profit:,.2f}"
)

print(
    f"Total Fixed Cost: Rs. "
    f"{total_fixed_cost:,.2f}"
)

print(
    f"Total Net Profit: Rs. "
    f"{total_net_profit:,.2f}"
)

print(
    f"Gross Profit Margin: "
    f"{gross_profit_margin:.2f}%"
)

print(
    f"Net Profit Margin: "
    f"{net_profit_margin:.2f}%"
)


# ============================================================
# 2. DAILY AVERAGES
# ============================================================

print(
    "\n2. AVERAGE DAILY PERFORMANCE"
)

print(
    f"Average Daily Sales: Rs. "
    f"{df['total_sales'].mean():,.2f}"
)

print(
    f"Average Daily Gross Profit: Rs. "
    f"{df['gross_profit'].mean():,.2f}"
)

print(
    f"Average Daily Fixed Cost: Rs. "
    f"{df['daily_fixed_cost'].mean():,.2f}"
)

print(
    f"Average Daily Net Profit: Rs. "
    f"{df['net_profit'].mean():,.2f}"
)


# ============================================================
# 3. BEST AND WORST SALES DAYS
# ============================================================

print(
    "\n3. BEST AND WORST SALES DAYS"
)

best_sales_day = (
    df.loc[
        df["total_sales"].idxmax()
    ]
)

worst_sales_day = (
    df.loc[
        df["total_sales"].idxmin()
    ]
)

print(
    "\nBest Sales Day:"
)

print(
    f"Date: "
    f"{best_sales_day['date'].date()}"
)

print(
    f"Sales: Rs. "
    f"{best_sales_day['total_sales']:,.2f}"
)

print(
    f"Net Profit: Rs. "
    f"{best_sales_day['net_profit']:,.2f}"
)

print(
    "\nWorst Sales Day:"
)

print(
    f"Date: "
    f"{worst_sales_day['date'].date()}"
)

print(
    f"Sales: Rs. "
    f"{worst_sales_day['total_sales']:,.2f}"
)

print(
    f"Net Profit: Rs. "
    f"{worst_sales_day['net_profit']:,.2f}"
)


# ============================================================
# 4. BEST AND WORST PROFIT DAYS
# ============================================================

print(
    "\n4. BEST AND WORST NET PROFIT DAYS"
)

best_profit_day = (
    df.loc[
        df["net_profit"].idxmax()
    ]
)

worst_profit_day = (
    df.loc[
        df["net_profit"].idxmin()
    ]
)

print(
    "\nBest Net Profit Day:"
)

print(
    f"Date: "
    f"{best_profit_day['date'].date()}"
)

print(
    f"Net Profit: Rs. "
    f"{best_profit_day['net_profit']:,.2f}"
)

print(
    f"Sales: Rs. "
    f"{best_profit_day['total_sales']:,.2f}"
)

print(
    "\nWorst Net Profit Day:"
)

print(
    f"Date: "
    f"{worst_profit_day['date'].date()}"
)

print(
    f"Net Profit: Rs. "
    f"{worst_profit_day['net_profit']:,.2f}"
)

print(
    f"Sales: Rs. "
    f"{worst_profit_day['total_sales']:,.2f}"
)


# ============================================================
# 5. PROFITABLE VS LOSS-MAKING DAYS
# ============================================================

print(
    "\n5. PROFITABLE VS LOSS-MAKING DAYS"
)

profitable_days = (
    df["net_profit"] > 0
).sum()

loss_days = (
    df["net_profit"] < 0
).sum()

break_even_days = (
    df["net_profit"] == 0
).sum()

print(
    f"Profitable Days: "
    f"{profitable_days}"
)

print(
    f"Loss-Making Days: "
    f"{loss_days}"
)

print(
    f"Break-Even Days: "
    f"{break_even_days}"
)

print(
    f"Profitable-Day Rate: "
    f"{profitable_days / len(df) * 100:.2f}%"
)


# ============================================================
# 6. MONTHLY PERFORMANCE
# ============================================================

print(
    "\n6. MONTHLY PERFORMANCE"
)

monthly_performance = (
    df
    .groupby(
        [
            "year",
            "month_number",
            "month_name"
        ],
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

monthly_performance[
    "net_profit_margin"
] = (
    monthly_performance[
        "net_profit"
    ]
    /
    monthly_performance[
        "total_sales"
    ]
    * 100
)

monthly_performance = (
    monthly_performance
    .sort_values(
        [
            "year",
            "month_number"
        ]
    )
)

print(
    monthly_performance
    .round(2)
    .to_string(
        index=False
    )
)


# ============================================================
# 7. PRODUCT CATEGORY PERFORMANCE
# ============================================================

print(
    "\n7. PRODUCT CATEGORY PERFORMANCE"
)

product_performance = pd.DataFrame(
    {
        "Category": [
            "Main Food",
            "Fries",
            "Afghani Burger",
            "Additional Food",
            "Loaded Cheese Fries",
            "Cold Drinks"
        ],

        "Sales": [
            df["main_sales"].sum(),
            df["fries_sales"].sum(),
            df[
                "afghani_burger_sales"
            ].sum(),
            df[
                "additional_food_sales"
            ].sum(),
            df[
                "loaded_fries_sales"
            ].sum(),
            df["drinks_sales"].sum()
        ],

        "Profit": [
            df["main_profit"].sum(),
            df["fries_profit"].sum(),
            df[
                "afghani_burger_profit"
            ].sum(),
            df[
                "additional_food_profit"
            ].sum(),
            df[
                "loaded_fries_profit"
            ].sum(),
            df["drinks_profit"].sum()
        ]
    }
)

product_performance[
    "Profit Margin %"
] = (
    product_performance[
        "Profit"
    ]
    /
    product_performance[
        "Sales"
    ]
    * 100
)

product_performance = (
    product_performance
    .sort_values(
        "Sales",
        ascending=False
    )
)

print(
    product_performance
    .round(2)
    .to_string(
        index=False
    )
)


# ============================================================
# 8. DAY-OF-WEEK PERFORMANCE
# ============================================================

print(
    "\n8. DAY-OF-WEEK PERFORMANCE"
)

day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

day_performance = (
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

day_performance[
    "day_name"
] = pd.Categorical(
    day_performance[
        "day_name"
    ],
    categories=day_order,
    ordered=True
)

day_performance = (
    day_performance
    .sort_values(
        "day_name"
    )
)

print(
    day_performance
    .round(2)
    .to_string(
        index=False
    )
)


# ============================================================
# 9. SAVE MONTHLY DATA
# ============================================================

OUTPUT_FILE = (
    PROJECT_FOLDER
    / "processed_data"
    / "taj_bites_monthly_summary.csv"
)

monthly_performance.to_csv(
    OUTPUT_FILE,
    index=False
)


# ============================================================
# FINAL MESSAGE
# ============================================================

print(
    "\n" + "=" * 75
)

print(
    "EXPLORATORY DATA ANALYSIS COMPLETE"
)

print(
    "=" * 75
)

print(
    "\nMonthly summary saved to:"
)

print(
    OUTPUT_FILE
)