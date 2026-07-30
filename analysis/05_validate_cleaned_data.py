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
# LOAD CLEANED DATA
# ============================================================

df = pd.read_csv(
    INPUT_FILE,
    parse_dates=["date"]
)


# ============================================================
# REQUIRED COLUMNS
# ============================================================

required_columns = [
    "file_name",
    "relative_path",
    "date",
    "main_cost",
    "main_sales",
    "main_profit",
    "fries_cost",
    "fries_sales",
    "fries_profit",
    "afghani_burger_cost",
    "afghani_burger_sales",
    "afghani_burger_profit",
    "additional_food_cost",
    "additional_food_sales",
    "additional_food_profit",
    "loaded_fries_cost",
    "loaded_fries_sales",
    "loaded_fries_profit",
    "drinks_cost",
    "drinks_sales",
    "drinks_profit",
    "daily_fixed_cost",
    "gross_profit",
    "net_profit",
    "total_sales"
]


# ============================================================
# HEADER
# ============================================================

print("\n" + "=" * 75)

print(
    "TAJ BITES CLEANED DATA VALIDATION"
)

print("=" * 75)


# ============================================================
# 1. REQUIRED COLUMN CHECK
# ============================================================

print(
    "\n1. REQUIRED COLUMN CHECK"
)

missing_columns = [
    column
    for column in required_columns
    if column not in df.columns
]

if missing_columns:

    print(
        "FAIL - Missing columns:"
    )

    for column in missing_columns:

        print(
            f"  - {column}"
        )

else:

    print(
        "PASS - All required columns are present."
    )


# ============================================================
# 2. DATASET INFORMATION
# ============================================================

print(
    "\n2. DATASET INFORMATION"
)

print(
    f"Rows: {len(df)}"
)

print(
    f"Columns: {len(df.columns)}"
)

print(
    f"Start date: "
    f"{df['date'].min().date()}"
)

print(
    f"End date: "
    f"{df['date'].max().date()}"
)


# ============================================================
# 3. MISSING VALUE CHECK
# ============================================================

print(
    "\n3. MISSING VALUE CHECK"
)

missing_values = (
    df.isna()
    .sum()
)

missing_values = (
    missing_values[
        missing_values > 0
    ]
)

if missing_values.empty:

    print(
        "PASS - No missing values found."
    )

else:

    print(
        "WARNING - Missing values found:"
    )

    print(
        missing_values
    )


# ============================================================
# 4. DUPLICATE DATE CHECK
# ============================================================

print(
    "\n4. DUPLICATE DATE CHECK"
)

duplicate_dates = (
    df[
        df["date"]
        .duplicated(
            keep=False
        )
    ]
    .sort_values(
        "date"
    )
)

if duplicate_dates.empty:

    print(
        "PASS - No duplicate dates found."
    )

else:

    print(
        "WARNING - Duplicate dates found:"
    )

    print(
        duplicate_dates[
            [
                "date",
                "file_name",
                "relative_path",
                "total_sales",
                "gross_profit",
                "net_profit"
            ]
        ]
        .to_string(
            index=False
        )
    )


# ============================================================
# 5. NEGATIVE SALES CHECK
# ============================================================

print(
    "\n5. NEGATIVE SALES CHECK"
)

sales_columns = [
    "total_sales",
    "main_sales",
    "fries_sales",
    "afghani_burger_sales",
    "additional_food_sales",
    "loaded_fries_sales",
    "drinks_sales"
]

negative_sales = {}

for column in sales_columns:

    count = (
        df[column] < 0
    ).sum()

    if count > 0:

        negative_sales[
            column
        ] = count


if not negative_sales:

    print(
        "PASS - No negative sales values found."
    )

else:

    print(
        "WARNING - Negative sales found:"
    )

    for column, count in (
        negative_sales.items()
    ):

        print(
            f"{column}: "
            f"{count}"
        )


# ============================================================
# 6. TOTAL SALES CHECK
# ============================================================

print(
    "\n6. TOTAL SALES CALCULATION CHECK"
)

product_sales_columns = [
    "main_sales",
    "fries_sales",
    "afghani_burger_sales",
    "additional_food_sales",
    "loaded_fries_sales",
    "drinks_sales"
]

df[
    "calculated_total_sales"
] = (
    df[
        product_sales_columns
    ]
    .sum(
        axis=1
    )
)

df[
    "total_sales_difference"
] = (
    df["total_sales"]
    -
    df[
        "calculated_total_sales"
    ]
)

sales_mismatches = (
    df[
        df[
            "total_sales_difference"
        ]
        .abs()
        > 0.01
    ]
)

if sales_mismatches.empty:

    print(
        "PASS - Total sales match "
        "the sum of all product sales."
    )

else:

    print(
        "WARNING - Total sales mismatches found:"
    )

    print(
        sales_mismatches[
            [
                "date",
                "total_sales",
                "calculated_total_sales",
                "total_sales_difference"
            ]
        ]
        .to_string(
            index=False
        )
    )


# ============================================================
# 7. GROSS PROFIT CHECK
# ============================================================

print(
    "\n7. GROSS PROFIT CALCULATION CHECK"
)

profit_columns = [
    "main_profit",
    "fries_profit",
    "afghani_burger_profit",
    "additional_food_profit",
    "loaded_fries_profit",
    "drinks_profit"
]

df[
    "calculated_gross_profit"
] = (
    df[
        profit_columns
    ]
    .sum(
        axis=1
    )
)

df[
    "gross_profit_difference"
] = (
    df["gross_profit"]
    -
    df[
        "calculated_gross_profit"
    ]
)

gross_profit_mismatches = (
    df[
        df[
            "gross_profit_difference"
        ]
        .abs()
        > 0.01
    ]
)

if gross_profit_mismatches.empty:

    print(
        "PASS - Gross profit "
        "calculations are valid."
    )

else:

    print(
        "WARNING - Gross profit "
        "mismatches found:"
    )

    print(
        gross_profit_mismatches[
            [
                "date",
                "gross_profit",
                "calculated_gross_profit",
                "gross_profit_difference"
            ]
        ]
        .to_string(
            index=False
        )
    )


# ============================================================
# 8. NET PROFIT CHECK
# ============================================================

print(
    "\n8. NET PROFIT CALCULATION CHECK"
)

df[
    "calculated_net_profit"
] = (
    df["gross_profit"]
    -
    df["daily_fixed_cost"]
)

df[
    "net_profit_difference"
] = (
    df["net_profit"]
    -
    df[
        "calculated_net_profit"
    ]
)

net_profit_mismatches = (
    df[
        df[
            "net_profit_difference"
        ]
        .abs()
        > 0.01
    ]
)

if net_profit_mismatches.empty:

    print(
        "PASS - Net profit "
        "calculations are valid."
    )

else:

    print(
        "WARNING - Net profit "
        "mismatches found:"
    )

    print(
        net_profit_mismatches[
            [
                "date",
                "net_profit",
                "calculated_net_profit",
                "net_profit_difference"
            ]
        ]
        .to_string(
            index=False
        )
    )


# ============================================================
# 9. NEGATIVE PROFIT CHECK
# ============================================================

print(
    "\n9. NEGATIVE PROFIT CHECK"
)

all_profit_columns = [
    "main_profit",
    "fries_profit",
    "afghani_burger_profit",
    "additional_food_profit",
    "loaded_fries_profit",
    "drinks_profit",
    "gross_profit",
    "net_profit"
]

for column in all_profit_columns:

    negative_count = (
        df[column] < 0
    ).sum()

    print(
        f"{column}: "
        f"{negative_count} "
        f"negative value(s)"
    )


# ============================================================
# 10. ZERO SALES CHECK
# ============================================================

print(
    "\n10. ZERO SALES CHECK"
)

for column in sales_columns:

    zero_count = (
        df[column] == 0
    ).sum()

    print(
        f"{column}: "
        f"{zero_count} "
        f"zero value(s)"
    )


# ============================================================
# 11. OVERALL FINANCIAL SUMMARY
# ============================================================

print(
    "\n11. OVERALL FINANCIAL SUMMARY"
)

financial_summary = pd.DataFrame(
    {
        "Metric": [
            "Total Sales",
            "Total Gross Profit",
            "Total Fixed Cost",
            "Total Net Profit"
        ],

        "Amount": [
            df["total_sales"].sum(),
            df["gross_profit"].sum(),
            df[
                "daily_fixed_cost"
            ].sum(),
            df["net_profit"].sum()
        ]
    }
)

financial_summary[
    "Amount"
] = (
    financial_summary[
        "Amount"
    ]
    .round(2)
)

print(
    financial_summary.to_string(
        index=False
    )
)


# ============================================================
# 12. SUMMARY STATISTICS
# ============================================================

print(
    "\n12. SUMMARY STATISTICS"
)

summary_columns = [
    "total_sales",
    "gross_profit",
    "daily_fixed_cost",
    "net_profit"
]

print(
    df[
        summary_columns
    ]
    .describe()
    .round(2)
)


# ============================================================
# FINAL RESULT
# ============================================================

print(
    "\n" + "=" * 75
)

print(
    "VALIDATION COMPLETE"
)

print(
    "=" * 75
)

print(
    "\nThe cleaned dataset contains "
    f"{len(df)} records."
)

print(
    "Duplicate dates remaining: "
    f"{df['date'].duplicated().sum()}"
)

print(
    "\nThe small Rs. 0.01 profit differences "
    "are normal rounding differences."
)