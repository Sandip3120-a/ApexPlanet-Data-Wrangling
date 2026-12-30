# ApexPlanet – Data Immersion & Wrangling

**ApexPlanet Data Analytics Internship | Task 1**

## 1. Project Overview

This project focuses on understanding, assessing, cleaning, and transforming a sales dataset using Python and Pandas as part of the ApexPlanet Data Analytics Internship.

The objective is to convert raw sales data into a clean, structured, and analysis-ready dataset.

## 2. Project Objectives

- Understand the structure and characteristics of the dataset.
- Create a data dictionary.
- Identify missing values, duplicates, inconsistencies, and outliers.
- Clean and standardize the dataset.
- Perform feature engineering.
- Generate an analysis-ready dataset.

## 3. Tools & Technologies

- Python
- Google Colab
- Pandas
- NumPy
- Microsoft Excel
- GitHub

## 4. Dataset Description

The dataset contains 1,000 sales transaction records and includes customer details, order information, product categories, quantities, unit prices, and total sales.

**Original dataset columns:** 12

**Final dataset columns:** 16

## 5. Data Quality Assessment

The initial assessment identified the following issues:

| Quality Check | Issue Count |
|---|---:|
| Missing Values | 33 |
| Exact Duplicate Rows | 0 |
| Duplicate Order ID Records | 9 |
| Customer Name Inconsistencies | 52 |
| Customer Age Inconsistencies | 50 |
| Customer Gender Inconsistencies | 34 |
| Total Sales Outliers | 19 |
| Incorrect Sales Calculations | 0 |

## 6. Data Cleaning & Transformation

The following operations were performed using Python and Pandas:

- Handled missing Age values using median imputation.
- Replaced missing City values with "Unknown".
- Removed exact duplicate rows.
- Converted Order_Date into datetime format.
- Standardized text columns.
- Converted numeric columns into appropriate data types.
- Validated sales calculations.
- Created new features using feature engineering.

### Feature Engineering

Four new columns were created:

1. `Order_Year` – Extracted year from the order date.
2. `Order_Month` – Extracted month number.
3. `Order_Month_Name` – Extracted month name.
4. `Order_Quarter` – Extracted quarterly information.

**Note:** Repeated Order IDs were retained for further investigation rather than automatically deleted. Identified sales outliers were also retained for further analysis.

## 7. Final Dataset Results

| Metric | Final Result |
|---|---:|
| Total Records | 1,000 |
| Total Columns | 16 |
| Missing Values | 0 |
| Exact Duplicate Rows | 0 |
| Repeated Order ID Occurrences | 8 |

The final dataset was successfully cleaned, transformed, validated, and exported into CSV format.

## 8. Repository Structure

```text
ApexPlanet-Data-Wrangling/
│
├── Dataset/
│   ├── Original_Dataset.xlsx
│   └── Cleaned_Dataset.csv
│
├── Documentation/
│   ├── Data_Dictionary.xlsx
│   └── Data_Quality_Report.xlsx
│
├── Python/
│   └── data_cleaning.py
│
└── README.md
```

## 9. Project Deliverables

- Original sales dataset.
- Data dictionary documenting dataset variables.
- Data quality assessment report.
- Python data cleaning and transformation script.
- Final cleaned and analysis-ready CSV dataset.

## 10. Project Outcome

Successfully completed the Data Immersion & Wrangling process using Python and Pandas.

The project provided practical experience in data exploration, data quality assessment, missing-value treatment, duplicate handling, data standardization, feature engineering, and dataset validation.

## 11. Author

**Sandip Patil**

ApexPlanet Data Analytics Internship – Task 1

**GitHub:** [ApexPlanet Data Wrangling Repository](https://github.com/Sandip3120-a/ApexPlanet-Data-Wrangling)
