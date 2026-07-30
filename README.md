# Taj Bites Business Performance Analysis

## Project Overview

This project analyzes daily sales, profitability, product-category performance, and business trends for Taj Bites, a food-service business.

The analysis covers **381 daily records** from **December 2022 through December 2023**. The project follows a complete data analytics workflow:

**Raw Excel files → Data audit → Data extraction → Data cleaning → Data validation → Exploratory analysis → Data-quality investigation → Business insights → Excel dashboard**

## Business Objectives

The analysis was designed to answer the following questions:

* How much revenue and net profit did the business generate?
* Which months delivered the strongest and weakest performance?
* Which product categories generated the most sales?
* Which days of the week performed best?
* How consistently was the business profitable?
* Were there any data-quality issues that could affect business conclusions?

## Key Results

* **Total Sales:** Rs. 4,772,545
* **Total Gross Profit:** Rs. 1,170,606
* **Total Net Profit:** Rs. 602,639
* **Gross Profit Margin:** 24.53%
* **Net Profit Margin:** 12.63%
* **Profitable Days:** 300 out of 381
* **Profitable-Day Rate:** 78.74%
* **Best Sales Month:** August 2023, with Rs. 507,125 in sales
* **Best Net Profit Month:** August 2023, with Rs. 99,336 in net profit
* **Highest-Sales Product Category:** Main Food
* **Highest Average-Sales Day:** Friday

## Key Business Insights

1. Taj Bites generated Rs. 4.77 million in sales and Rs. 602,639 in net profit during the analysis period.

2. The business was profitable on approximately 79% of recorded days, although 81 days generated net losses.

3. August 2023 was the strongest month for both sales and net profit.

4. Friday generated the highest average daily sales, while Tuesday generated the lowest average daily sales.

5. Net profit margin declined significantly toward the end of 2023, reaching 2.86% in December.

6. Main Food was the largest revenue-generating category, while Fries delivered a stronger reported profit margin.

7. The reported Additional Food profit values were identified as unreliable and excluded from category-profit comparisons.

## Tools and Technologies

* **Python**
* **Pandas**
* **NumPy**
* **Matplotlib**
* **Microsoft Excel**
* **Excel PivotTables**
* **Excel Charts**
* **Data Cleaning**
* **Data Validation**
* **Exploratory Data Analysis**
* **Business Performance Analysis**

## Project Structure

```text
Taj-Bites-Analytics/
│
├── analysis/
│   ├── 01_audit_workbooks.py
│   ├── 02_inspect_workbook.py
│   ├── 03_check_calculated_values.py
│   ├── 04_extract_daily_summary.py
│   ├── 04_validate_daily_summary.py
│   ├── 05_validate_cleaned_data.py
│   ├── 06_remove_duplicate_dates.py
│   ├── 07_exploratory_data_analysis.py
│   ├── 08_investigate_category_profit.py
│   └── 09_final_business_analysis.py
│
├── audit/
│   └── workbook_audit.csv
│
├── excel_dashboard/
│   └── Taj_Bites_Analytics_Dashboard.xlsx
│
├── outputs/
│   ├── charts/
│   ├── tables/
│   └── business_insights.txt
│
├── processed_data/
│   ├── taj_bites_daily_summary_clean.csv
│   └── taj_bites_monthly_summary.csv
│
└── README.md
```

## Data Cleaning and Validation

The raw source files were audited and consolidated into a daily business-performance dataset.

The validation process checked:

* Required columns
* Missing values
* Duplicate dates
* Negative sales values
* Total-sales calculations
* Gross-profit calculations
* Net-profit calculations
* Negative-profit records
* Zero-sales records

Six duplicate dates were identified and removed. The final cleaned dataset contains **381 records**, with no remaining duplicate dates and no missing values.

Small Rs. 0.01 differences in some profit calculations were treated as normal rounding differences.

## Data-Quality Finding

The Additional Food category showed reported profit values substantially greater than sales on multiple dates. Because these values produced unrealistic profit margins, Additional Food profit was excluded from category-profit comparisons.

The source data was preserved, and the issue was documented rather than silently changing the original values.

## Dashboard

The Excel dashboard includes:

* Total Sales
* Total Gross Profit
* Total Net Profit
* Net Profit Margin
* Profitable Days
* Loss-Making Days
* Monthly Sales Trend
* Monthly Net Profit Trend
* Sales by Product Category
* Key Business Insights

## How to Run

1. Clone the repository.
2. Install the required Python packages:

```bash
pip install pandas numpy matplotlib openpyxl
```

3. Run the analysis scripts in numerical order.

4. Open the Excel dashboard:

```text
excel_dashboard/Taj_Bites_Analytics_Dashboard.xlsx
```

## Author

**Ahmed Khalid**
Data Analyst

Portfolio: https://ahmedkhalidse8.github.io
