# ApexPlanet – Data Immersion & Wrangling

## Project Overview
This project focuses on understanding, assessing, cleaning, and transforming a sales dataset using Python and Pandas as part of the ApexPlanet Data Analytics Internship.

## Objectives
- Understand the structure and characteristics of the dataset.
- Create a data dictionary.
- Identify missing values, duplicates, inconsistencies, and outliers.
- Clean and standardize the dataset.
- Perform feature engineering.
- Generate an analysis-ready dataset.

## Tools & Technologies
- Python
- Google Colab
- Pandas
- NumPy
- Microsoft Excel
- GitHub

## Dataset Description
The dataset contains 1,000 sales transaction records and includes customer details, order information, product categories, quantities, unit prices, and total sales.

## Data Quality Assessment
The initial assessment identified:
- 33 missing values.
- 0 exact duplicate rows.
- 9 records associated with repeated Order IDs.
- 52 customer name inconsistencies.
- 50 customer age inconsistencies.
- 34 customer gender inconsistencies.
- 19 total sales outliers.
- 0 incorrect sales calculations.

## Data Cleaning & Transformation
- Handled missing Age values using median imputation.
- Replaced missing City values with "Unknown".
- Removed exact duplicate rows.
- Converted Order_Date into datetime format.
- Standardized text columns.
- Converted numeric columns into appropriate data types.
- Validated sales calculations.
- Created Order_Year, Order_Month, Order_Month_Name, and Order_Quarter.

Repeated Order IDs were retained for further investigation rather than automatically deleted.

## Final Dataset Results
- Total records: 1,000
- Total columns: 16
- Missing values: 0
- Exact duplicate rows: 0
- Repeated Order IDs: 8 occurrences beyond the first

## Deliverables
- Original sales dataset
- Data dictionary
- Data quality report
- Python data cleaning script
- Cleaned CSV dataset

## Author
Sandip Patil

**Project:** ApexPlanet Data Analytics Internship – Task 1
