import pandas as pd
from pathlib import Path

# ============================================================
# FILE PATH
# ============================================================

project_folder = Path(__file__).resolve().parent.parent

data_file = (
    project_folder
    / "processed_data"
    / "taj_bites_daily_summary_clean.csv"
)

# ============================================================
# LOAD DATA
# ============================================================

df = pd.read_csv(data_file)

# Convert date to datetime
df["date"] = pd.to_datetime(df["date"])

# ============================================================
# INVESTIGATE PRODUCT CATEGORIES
# ============================================================

categories = [
    {
        "name": "Main Food",
        "sales_column": "main_sales",
        "profit_column": "main_profit"
    },
    {
        "name": "Fries",
        "sales_column": "fries_sales",
        "profit_column": "fries_profit"
    },
    {
        "name": "Afghani Burger",
        "sales_column": "afghani_burger_sales",
        "profit_column": "afghani_burger_profit"
    },
    {
        "name": "Additional Food",
        "sales_column": "additional_food_sales",
        "profit_column": "additional_food_profit"
    },
    {
        "name": "Loaded Cheese Fries",
        "sales_column": "loaded_fries_sales",
        "profit_column": "loaded_fries_profit"
    },
    {
        "name": "Cold Drinks",
        "sales_column": "drinks_sales",
        "profit_column": "drinks_profit"
    }
]

print("\n" + "=" * 75)
print("TAJ BITES PRODUCT CATEGORY PROFIT INVESTIGATION")
print("=" * 75)

for category in categories:

    category_name = category["name"]
    sales_column = category["sales_column"]
    profit_column = category["profit_column"]

    total_sales = df[sales_column].sum()
    total_profit = df[profit_column].sum()

    if total_sales != 0:
        profit_margin = (total_profit / total_sales) * 100
    else:
        profit_margin = 0

    print(f"\n{category_name.upper()}")

    print(f"Total Sales: Rs. {total_sales:,.2f}")
    print(f"Total Profit: Rs. {total_profit:,.2f}")
    print(f"Profit Margin: {profit_margin:,.2f}%")

    # Find rows where profit is greater than sales
    unusual_rows = df[
        (df[profit_column] > df[sales_column])
        & (df[sales_column] > 0)
    ][
        [
            "date",
            sales_column,
            profit_column
        ]
    ].copy()

    if len(unusual_rows) > 0:

        unusual_rows["profit_margin_percent"] = (
            unusual_rows[profit_column]
            / unusual_rows[sales_column]
            * 100
        )

        print(
            f"\nWARNING: "
            f"{len(unusual_rows)} row(s) have profit greater than sales."
        )

        print(
            unusual_rows
            .sort_values(
                by="profit_margin_percent",
                ascending=False
            )
            .to_string(index=False)
        )

    else:

        print(
            "\nPASS - No rows found where profit is greater than sales."
        )

print("\n" + "=" * 75)
print("INVESTIGATION COMPLETE")
print("=" * 75)