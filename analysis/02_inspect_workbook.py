from pathlib import Path
import openpyxl

# --------------------------------------------------
# PATH
# --------------------------------------------------

PROJECT_FOLDER = Path(
    r"D:\Project\Job\Taj-Bites-Analytics"
)

SAMPLE_FILE = (
    PROJECT_FOLDER
    / "raw-data"
    / "Dec 2022"
    / "02 Dec 2022.xlsx"
)

# --------------------------------------------------
# LOAD WORKBOOK
# --------------------------------------------------

workbook = openpyxl.load_workbook(
    SAMPLE_FILE,
    data_only=False
)

worksheet = workbook["Sheet1"]

# --------------------------------------------------
# PRINT EVERY NON-EMPTY CELL
# --------------------------------------------------

for row in worksheet.iter_rows():

    values = []

    for cell in row:

        if cell.value is not None:

            values.append(
                f"{cell.coordinate} = {cell.value}"
            )

    if values:

        print(" | ".join(values))

workbook.close()