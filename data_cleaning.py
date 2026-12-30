
import pandas as pd
import numpy as np

# 1. Load original dataset
df = pd.read_excel(
    "ApexPlanet_DataAnalytics_Dataset.xlsx",
    sheet_name="Sales_Dataset"
)

# 2. Create working copy
df_clean = df.copy()

# 3. Handle missing values
median_age = df_clean["Age"].median()

df_clean["Age"] = df_clean["Age"].fillna(median_age)
df_clean["City"] = df_clean["City"].fillna("Unknown")

# 4. Remove exact duplicate rows
df_clean = df_clean.drop_duplicates()

# 5. Convert date format
df_clean["Order_Date"] = pd.to_datetime(
    df_clean["Order_Date"],
    errors="coerce"
)

# 6. Standardize text columns
text_columns = [
    "Order_ID", "Customer_ID", "Customer_Name",
    "Gender", "City", "Product", "Category"
]

for col in text_columns:
    df_clean[col] = (
        df_clean[col].astype("string").str.strip()
    )

for col in ["Gender", "City", "Product", "Category"]:
    df_clean[col] = df_clean[col].str.title()

# 7. Convert numeric columns
numeric_columns = [
    "Age", "Quantity", "Unit_Price", "Total_Sales"
]

for col in numeric_columns:
    df_clean[col] = pd.to_numeric(
        df_clean[col], errors="coerce"
    )

# 8. Feature engineering
df_clean["Order_Year"] = df_clean["Order_Date"].dt.year
df_clean["Order_Month"] = df_clean["Order_Date"].dt.month
df_clean["Order_Month_Name"] = (
    df_clean["Order_Date"].dt.month_name()
)
df_clean["Order_Quarter"] = df_clean["Order_Date"].dt.quarter

# 9. Generate duplicate Order ID report
duplicate_orders = df_clean[
    df_clean["Order_ID"].duplicated(keep=False)
]

duplicate_orders.to_csv(
    "Duplicate_Order_ID_Report.csv", index=False
)

# 10. Final validation
print("Final Dataset Shape:", df_clean.shape)
print("Missing Values:", df_clean.isnull().sum().sum())
print("Exact Duplicates:", df_clean.duplicated().sum())
print(
    "Duplicate Order IDs:",
    df_clean["Order_ID"].duplicated().sum()
)

# 11. Export cleaned dataset
df_clean.to_csv(
    "ApexPlanet_Cleaned_Dataset.csv",
    index=False
)

print("Cleaning completed successfully!")
