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
    / "taj_bites_daily_summary.csv"
)


# ============================================================
# LOAD DATA
# ============================================================

df = pd.read_csv(
    INPUT_FILE,
    parse_dates=["date"]
)


# ============================================================
# BASIC INFORMATION
# ============================================================

print("\n" + "=" * 70)
print("TAJ BITES DAILY SUMMARY VALIDATION")
print("=" * 70)

print("\nDATASET SHAPE")
print(
    f"Rows: {df.shape[0]}"
)
print(
    f"Columns: {df.shape[1]}"
)

print("\nDATE RANGE")
print(
    f"Start: {df['date'].min()}"
)
print(
    f"End:   {df['date'].max()}"
)


# ============================================================
# MISSING VALUES
# ============================================================

print("\nMISSING VALUES")

missing_values = (
    df.isna()
    .sum()
    .sort_values(
        ascending=False
    )
)

print(
    missing_values[
        missing_values > 0
    ]
)


# ============================================================
# DUPLICATE DATES
# ============================================================

print("\nDUPLICATE DATES")

duplicate_dates = df[
    df.duplicated(
        subset=["date"],
        keep=False
    )
].sort_values(
    "date"
)

if duplicate_dates.empty:

    print(
        "No duplicate dates found."
    )

else:

    print(
        duplicate_dates[
            [
                "date",
                "file_name",
                "relative_path"
            ]
        ].to_string(
            index=False
        )
    )


# ============================================================
# NEGATIVE VALUES
# ============================================================

financial_columns = [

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
    "net_profit"
]

print("\nNEGATIVE VALUE COUNTS")

for column in financial_columns:

    negative_count = (
        df[column] < 0
    ).sum()

    if negative_count > 0:

        print(
            f"{column}: "
            f"{negative_count}"
        )


# ============================================================
# ZERO SALES CHECK
# ============================================================

sales_columns = [

    "main_sales",
    "fries_sales",
    "afghani_burger_sales",
    "additional_food_sales",
    "loaded_fries_sales",
    "drinks_sales"
]

print("\nZERO VALUES IN SALES COLUMNS")

for column in sales_columns:

    zero_count = (
        df[column] == 0
    ).sum()

    print(
        f"{column}: "
        f"{zero_count}"
    )


# ============================================================
# SUMMARY STATISTICS
# ============================================================

print("\nSUMMARY STATISTICS")

print(
    df[
        financial_columns
    ].describe()
    .round(2)
    .to_string()
)


# ============================================================
# PREVIEW
# ============================================================

print("\nFIRST 10 ROWS")

print(
    df.head(10)
    .to_string(
        index=False
    )
)


print("\n" + "=" * 70)
print("VALIDATION COMPLETE")
print("=" * 70)