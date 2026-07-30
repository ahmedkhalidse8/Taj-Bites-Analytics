from pathlib import Path
import pandas as pd
import openpyxl
import re
from datetime import datetime

# --------------------------------------------------
# PATHS
# --------------------------------------------------

PROJECT_FOLDER = Path(r"D:\Project\Job\Taj-Bites-Analytics")

RAW_DATA_FOLDER = PROJECT_FOLDER / "raw-data"
AUDIT_FOLDER = PROJECT_FOLDER / "audit"

AUDIT_FOLDER.mkdir(exist_ok=True)

# --------------------------------------------------
# DATE EXTRACTION
# --------------------------------------------------

def extract_date(file_path):
    """
    Extract a date from filenames such as:
    02 Dec 2022.xlsx
    01 June 2023.xlsx
    """

    file_name = file_path.stem

    # Fix encoded spaces and repeated spaces
    file_name = file_name.replace("%20", " ")
    file_name = re.sub(r"\s+", " ", file_name).strip()

    # Remove duplicate suffixes such as _1
    file_name = re.sub(r"_\d+$", "", file_name)

    date_formats = [
        "%d %b %Y",
        "%d %B %Y"
    ]

    for date_format in date_formats:
        try:
            return datetime.strptime(
                file_name,
                date_format
            ).date()
        except ValueError:
            pass

    return None


# --------------------------------------------------
# AUDIT WORKBOOKS
# --------------------------------------------------

audit_results = []

excel_files = list(
    RAW_DATA_FOLDER.rglob("*.xlsx")
)

print(f"Excel files found: {len(excel_files)}")
print("Starting workbook audit...\n")

for file_path in excel_files:

    record = {
        "file_name": file_path.name,
        "relative_path": str(
            file_path.relative_to(PROJECT_FOLDER)
        ),
        "folder": file_path.parent.name,
        "date_from_filename": extract_date(file_path),
        "status": "Unknown",
        "sheet_names": None,
        "sheet1_rows": None,
        "sheet1_columns": None,
        "error_message": None
    }

    try:

        workbook = openpyxl.load_workbook(
            file_path,
            read_only=True,
            data_only=False
        )

        record["sheet_names"] = ", ".join(
            workbook.sheetnames
        )

        if "Sheet1" in workbook.sheetnames:

            worksheet = workbook["Sheet1"]

            record["sheet1_rows"] = (
                worksheet.max_row
            )

            record["sheet1_columns"] = (
                worksheet.max_column
            )

        record["status"] = "Valid"

        workbook.close()

    except Exception as error:

        record["status"] = "Error"

        record["error_message"] = str(error)

    audit_results.append(record)

    print(
        f"{record['status']:>5} | "
        f"{file_path.name}"
    )


# --------------------------------------------------
# SAVE AUDIT
# --------------------------------------------------

audit_df = pd.DataFrame(
    audit_results
)

audit_df = audit_df.sort_values(
    by="date_from_filename",
    na_position="last"
)

output_file = (
    AUDIT_FOLDER /
    "workbook_audit.csv"
)

audit_df.to_csv(
    output_file,
    index=False
)

print("\nAudit complete.")
print(f"Audit saved to:\n{output_file}")

print("\nSUMMARY")

print(
    f"Total files: {len(audit_df)}"
)

print(
    "\nFile status:"
)

print(
    audit_df["status"]
    .value_counts()
)

print(
    "\nWorkbook structures:"
)

print(
    audit_df[
        [
            "sheet1_rows",
            "sheet1_columns"
        ]
    ]
    .value_counts()
)