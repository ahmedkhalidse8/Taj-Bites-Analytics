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

OUTPUT_FILE = (
    PROJECT_FOLDER
    / "processed_data"
    / "taj_bites_daily_summary_clean.csv"
)


# ============================================================
# LOAD DATA
# ============================================================

daily_summary = pd.read_csv(
    INPUT_FILE
)

# Convert the date column into datetime format
daily_summary["date"] = pd.to_datetime(
    daily_summary["date"]
)


# ============================================================
# RECORDS TO REMOVE
# ============================================================

records_to_remove = [

    # Root-level duplicate:
    # Keep Sep 2023\06 Sep 2023.xlsx
    {
        "date": "2023-09-06",
        "relative_path": "06 Sep 2023.xlsx"
    },

    # Root-level duplicate:
    # Keep Sep 2023\22 Sep 2023.xlsx
    {
        "date": "2023-09-22",
        "relative_path": "22 Sep 2023.xlsx"
    },

    # Root-level duplicate:
    # Keep Nov 2023\01 Nov 2023.xlsx
    {
        "date": "2023-11-01",
        "relative_path": "01 Nov 2023.xlsx"
    },

    # Duplicate copy:
    # Keep Nov 2023\01 Nov 2023.xlsx
    {
        "date": "2023-11-01",
        "relative_path": "Nov 2023\\01 Nov 2023_1.xlsx"
    },

    # Incorrectly placed in Oct 2023 folder:
    # Keep Nov 2023\16 Nov 2023.xlsx
    {
        "date": "2023-11-16",
        "relative_path": "Oct 2023\\16 Nov 2023.xlsx"
    },

    # Root-level duplicate:
    # Keep Dec 2023\22 Dec 2023.xlsx
    {
        "date": "2023-12-22",
        "relative_path": "22 Dec 2023.xlsx"
    }
]


# ============================================================
# REMOVE DUPLICATE RECORDS
# ============================================================

rows_before = len(
    daily_summary
)

for record in records_to_remove:

    record_date = pd.Timestamp(
        record["date"]
    )

    record_path = (
        record["relative_path"]
    )

    matching_rows = (
        daily_summary["date"].eq(
            record_date
        )
        &
        daily_summary["relative_path"].eq(
            record_path
        )
    )

    number_of_matches = (
        matching_rows.sum()
    )

    if number_of_matches == 1:

        daily_summary = (
            daily_summary.loc[
                ~matching_rows
            ]
        )

        print(
            "REMOVED | "
            f"{record_date.date()} | "
            f"{record_path}"
        )

    else:

        print(
            "WARNING | Expected 1 record, "
            f"found {number_of_matches} | "
            f"{record_date.date()} | "
            f"{record_path}"
        )


# ============================================================
# SORT DATA
# ============================================================

daily_summary = (
    daily_summary
    .sort_values(
        "date"
    )
    .reset_index(
        drop=True
    )
)


# ============================================================
# FINAL VALIDATION
# ============================================================

duplicate_dates = (
    daily_summary["date"]
    .duplicated()
    .sum()
)

rows_after = len(
    daily_summary
)


# ============================================================
# SAVE CLEAN DATA
# ============================================================

daily_summary.to_csv(
    OUTPUT_FILE,
    index=False
)


# ============================================================
# RESULTS
# ============================================================

print(
    "\n"
    + "=" * 70
)

print(
    "DUPLICATE REMOVAL COMPLETE"
)

print(
    "=" * 70
)

print(
    f"\nRows before: {rows_before}"
)

print(
    f"Rows removed: {rows_before - rows_after}"
)

print(
    f"Rows after: {rows_after}"
)

print(
    f"\nDuplicate dates remaining: "
    f"{duplicate_dates}"
)

if duplicate_dates == 0:

    print(
        "PASS - Every date now has "
        "only one record."
    )

else:

    print(
        "WARNING - Duplicate dates "
        "still remain."
    )

print(
    f"\nClean file saved to:\n"
    f"{OUTPUT_FILE}"
)