from pathlib import Path
import openpyxl

# Select one workbook for testing
file_path = Path(
    r"D:\Project\Job\Taj-Bites-Analytics\raw-data\Apr 2023\01 Apr 2023.xlsx"
)

# Load formulas
wb_formula = openpyxl.load_workbook(
    file_path,
    data_only=False
)

# Load calculated values
wb_values = openpyxl.load_workbook(
    file_path,
    data_only=True
)

ws_formula = wb_formula.active
ws_values = wb_values.active

# Important summary cells
cells_to_check = [
    "G26",  # Main section total cost
    "G27",  # Main section total sales
    "G28",  # Main section profit
    "O16",  # Fries total cost
    "O17",  # Fries total sales
    "O18",  # Fries profit
    "W5",   # Afghani burger total cost
    "W6",   # Afghani burger total sales
    "W7",   # Afghani burger profit
    "W25",  # Another food section total cost
    "W26",  # Another food section total sales
    "W27",  # Another food section profit
    "AH31", # Cold drinks total cost
    "AH32", # Cold drinks total sales
    "AH33", # Cold drinks profit
    "J35",  # Daily fixed cost
    "J36",  # Gross profit
    "J37"   # Net profit
]

print("\nFORMULAS VS SAVED VALUES\n")

for cell in cells_to_check:
    formula = ws_formula[cell].value
    value = ws_values[cell].value

    print(
        f"{cell:<5} | "
        f"Formula: {str(formula):<35} | "
        f"Saved value: {value}"
    )