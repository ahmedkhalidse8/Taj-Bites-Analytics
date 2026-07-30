from pathlib import Path
import re
from urllib.parse import unquote

import openpyxl
import pandas as pd


# ============================================================
# PATHS
# ============================================================

PROJECT_FOLDER = Path(
    r"D:\Project\Job\Taj-Bites-Analytics"
)

RAW_DATA_FOLDER = (
    PROJECT_FOLDER
    / "raw-data"
)

OUTPUT_FILE = (
    PROJECT_FOLDER
    / "processed_data"
    / "taj_bites_daily_summary.csv"
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def clean_number(value):
    """
    Convert Excel values into numbers.

    Empty cells become 0.
    Non-numeric values become 0.
    """

    if value is None:
        return 0.0

    try:
        return float(value)

    except (TypeError, ValueError):
        return 0.0


def extract_date_from_filename(file_path):
    """
    Extract dates from filenames such as:

    01 Apr 2023.xlsx
    17  Dec 2022.xlsx
    22%20Dec%202022.xlsx
    01 Nov 2023_1.xlsx
    01 June 2023.xlsx
    """

    file_name = unquote(
        file_path.stem
    )

    # Remove duplicate suffixes such as _1
    file_name = re.sub(
        r"_\d+$",
        "",
        file_name
    )

    # Replace multiple spaces with one space
    file_name = re.sub(
        r"\s+",
        " ",
        file_name
    ).strip()

    # Convert full month names to abbreviations
    month_replacements = {
        "January": "Jan",
        "February": "Feb",
        "March": "Mar",
        "April": "Apr",
        "June": "Jun",
        "July": "Jul",
        "August": "Aug",
        "September": "Sep",
        "October": "Oct",
        "November": "Nov",
        "December": "Dec"
    }

    for full_month, short_month in (
        month_replacements.items()
    ):

        file_name = re.sub(
            full_month,
            short_month,
            file_name,
            flags=re.IGNORECASE
        )

    return pd.to_datetime(
        file_name,
        format="%d %b %Y",
        errors="coerce"
    )


# ============================================================
# FIND ALL EXCEL FILES
# ============================================================

excel_files = sorted(
    RAW_DATA_FOLDER.rglob(
        "*.xlsx"
    )
)

print(
    f"Excel files found: "
    f"{len(excel_files)}"
)

print(
    "\nExtracting daily summaries...\n"
)


# ============================================================
# EXTRACT DATA
# ============================================================

records = []

for number, file_path in enumerate(
    excel_files,
    start=1
):

    try:

        # data_only=True reads the saved
        # calculated values from Excel
        workbook = (
            openpyxl.load_workbook(
                file_path,
                data_only=True,
                read_only=True
            )
        )

        worksheet = workbook.active

        # ----------------------------------------------------
        # EXTRACT VALUES
        # ----------------------------------------------------

        main_cost = clean_number(
            worksheet["G26"].value
        )

        main_sales = clean_number(
            worksheet["G27"].value
        )

        main_profit = clean_number(
            worksheet["G28"].value
        )


        fries_cost = clean_number(
            worksheet["O16"].value
        )

        fries_sales = clean_number(
            worksheet["O17"].value
        )

        fries_profit = clean_number(
            worksheet["O18"].value
        )


        afghani_burger_cost = clean_number(
            worksheet["W5"].value
        )

        afghani_burger_sales = clean_number(
            worksheet["W6"].value
        )

        afghani_burger_profit = clean_number(
            worksheet["W7"].value
        )


        additional_food_cost = clean_number(
            worksheet["W13"].value
        )

        additional_food_sales = clean_number(
            worksheet["W14"].value
        )

        additional_food_profit = clean_number(
            worksheet["W15"].value
        )


        loaded_fries_cost = clean_number(
            worksheet["W25"].value
        )

        loaded_fries_sales = clean_number(
            worksheet["W26"].value
        )

        loaded_fries_profit = clean_number(
            worksheet["W27"].value
        )


        drinks_cost = clean_number(
            worksheet["AH31"].value
        )

        drinks_sales = clean_number(
            worksheet["AH32"].value
        )

        drinks_profit = clean_number(
            worksheet["AH33"].value
        )


        daily_fixed_cost = clean_number(
            worksheet["J35"].value
        )


        # ----------------------------------------------------
        # CALCULATE TOTAL DAILY SALES
        # ----------------------------------------------------

        total_sales = (

            main_sales

            + fries_sales

            + afghani_burger_sales

            + additional_food_sales

            + loaded_fries_sales

            + drinks_sales
        )


        # ----------------------------------------------------
        # CALCULATE GROSS PROFIT
        # ----------------------------------------------------

        calculated_gross_profit = (

            main_profit

            + fries_profit

            + afghani_burger_profit

            + additional_food_profit

            + loaded_fries_profit

            + drinks_profit
        )


        # ----------------------------------------------------
        # CALCULATE NET PROFIT
        # ----------------------------------------------------

        calculated_net_profit = (

            calculated_gross_profit

            - daily_fixed_cost
        )


        # ----------------------------------------------------
        # CREATE RECORD
        # ----------------------------------------------------

        record = {

            # File information
            "file_name": (
                file_path.name
            ),

            "relative_path": str(
                file_path.relative_to(
                    RAW_DATA_FOLDER
                )
            ),

            "date": (
                extract_date_from_filename(
                    file_path
                )
            ),


            # Main food
            "main_cost": main_cost,

            "main_sales": main_sales,

            "main_profit": main_profit,


            # Fries
            "fries_cost": fries_cost,

            "fries_sales": fries_sales,

            "fries_profit": fries_profit,


            # Afghani burger
            "afghani_burger_cost": (
                afghani_burger_cost
            ),

            "afghani_burger_sales": (
                afghani_burger_sales
            ),

            "afghani_burger_profit": (
                afghani_burger_profit
            ),


            # Additional food
            "additional_food_cost": (
                additional_food_cost
            ),

            "additional_food_sales": (
                additional_food_sales
            ),

            "additional_food_profit": (
                additional_food_profit
            ),


            # Loaded fries
            "loaded_fries_cost": (
                loaded_fries_cost
            ),

            "loaded_fries_sales": (
                loaded_fries_sales
            ),

            "loaded_fries_profit": (
                loaded_fries_profit
            ),


            # Drinks
            "drinks_cost": drinks_cost,

            "drinks_sales": drinks_sales,

            "drinks_profit": drinks_profit,


            # Calculated totals
            "total_sales": total_sales,

            "daily_fixed_cost": (
                daily_fixed_cost
            ),

            "gross_profit": (
                calculated_gross_profit
            ),

            "net_profit": (
                calculated_net_profit
            )
        }


        records.append(
            record
        )


        print(
            f"[{number}/{len(excel_files)}] "
            f"Extracted | "
            f"{file_path.name}"
        )


        workbook.close()


    except Exception as error:

        print(
            f"[{number}/{len(excel_files)}] "
            f"FAILED | "
            f"{file_path.name} | "
            f"{error}"
        )


# ============================================================
# CREATE DATAFRAME
# ============================================================

daily_summary = pd.DataFrame(
    records
)


# Sort by date
daily_summary = (
    daily_summary
    .sort_values(
        "date"
    )
)


# Round financial columns
numeric_columns = (
    daily_summary
    .select_dtypes(
        include="number"
    )
    .columns
)

daily_summary[
    numeric_columns
] = (
    daily_summary[
        numeric_columns
    ]
    .round(2)
)


# ============================================================
# SAVE DATA
# ============================================================

daily_summary.to_csv(
    OUTPUT_FILE,
    index=False
)


# ============================================================
# RESULTS
# ============================================================

print(
    "\n" + "=" * 65
)

print(
    "EXTRACTION COMPLETE"
)

print(
    "=" * 65
)


print(
    f"\nRows created: "
    f"{len(daily_summary)}"
)

print(
    f"Columns created: "
    f"{len(daily_summary.columns)}"
)


print(
    f"\nDate range: "
    f"{daily_summary['date'].min()} "
    f"to "
    f"{daily_summary['date'].max()}"
)


print(
    "\nMissing dates:"
)

print(
    daily_summary[
        "date"
    ]
    .isna()
    .sum()
)


print(
    "\nPreview:"
)

print(
    daily_summary[
        [
            "date",
            "total_sales",
            "gross_profit",
            "net_profit"
        ]
    ]
    .head()
)


print(
    f"\nSaved to:\n"
    f"{OUTPUT_FILE}"
)