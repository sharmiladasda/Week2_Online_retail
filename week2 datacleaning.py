
import pandas as pd
import numpy as np
import os

# Define file paths
input_file = "Data/Raw/online_retail_50000_raw.csv"

# Load the raw dataset
df = pd.read_csv(input_file, encoding="latin1")

print("=" * 55)
print("ONLINE RETAIL DATA CLEANING")
print("=" * 55)

# Display original dataset information
print("\n1. ORIGINAL DATASET SHAPE")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n2. MISSING VALUES BEFORE CLEANING")
print(df.isnull().sum())

print("\n3. DUPLICATES BEFORE CLEANING")
print("Duplicate rows:", df.duplicated().sum())

print("\n4. DATA TYPES BEFORE CLEANING")
print(df.dtypes)

# 5. REMOVE DUPLICATE RECORDS
df.drop_duplicates(inplace=True)

print("\n5. DUPLICATES AFTER CLEANING")
print("Duplicate rows:", df.duplicated().sum())

print("Rows remaining:", len(df))

# 6. HANDLE MISSING VALUES

# Fill missing product descriptions
df["Description"] = df["Description"].fillna("Unknown Product")

# Fill missing customer IDs with 0
df["CustomerID"] = df["CustomerID"].fillna(0)

print("\n6. MISSING VALUES AFTER CLEANING")
print(df.isnull().sum())
# 7. STANDARDIZE COLUMN NAMES

df.columns = [
    "invoice_no",
    "stock_code",
    "description",
    "quantity",
    "invoice_date",
    "unit_price",
    "customer_id",
    "country"
]

# 8. CONVERT DATA TYPES

df["invoice_date"] = pd.to_datetime(
    df["invoice_date"],
    errors="coerce"
)

df["customer_id"] = df["customer_id"].astype("int64")
df["quantity"] = df["quantity"].astype("int64")
df["unit_price"] = df["unit_price"].astype("float64")

print("\n7. STANDARDIZED COLUMN NAMES")
print(df.columns.tolist())

print("\n8. UPDATED DATA TYPES")
print(df.dtypes)
# 9. CHECK UNUSUAL SALES VALUES

print("\n9. NEGATIVE QUANTITIES")
print("Negative quantity rows:", (df["quantity"] < 0).sum())

print("\n10. ZERO OR NEGATIVE UNIT PRICES")
print("Zero or negative price rows:", (df["unit_price"] <= 0).sum())

print("\n11. QUANTITY SUMMARY")
print(df["quantity"].describe())

print("\n12. UNIT PRICE SUMMARY")
print(df["unit_price"].describe())
# 13. INSPECT ZERO AND NEGATIVE PRICES

print("\nZERO PRICE ROWS:")
print(df[df["unit_price"] == 0].head(10))

print("\nNEGATIVE PRICE ROWS:")
print(df[df["unit_price"] < 0].head(10))

print("\nZERO QUANTITY ROWS:")
print("Count:", (df["quantity"] == 0).sum())

# 12. REMOVE ZERO-PRICE RECORDS

before_removal = len(df)

df = df[df["unit_price"] > 0].copy()

removed_rows = before_removal - len(df)

print("\n12. ZERO-PRICE RECORDS REMOVED")
print("Rows removed:", removed_rows)
print("Rows remaining:", len(df))
# 12. REMOVE ZERO-PRICE RECORDS

before_removal = len(df)

df = df[df["unit_price"] > 0].copy()

removed_rows = before_removal - len(df)

print("\n12. ZERO-PRICE RECORDS REMOVED")
print("Rows removed:", removed_rows)
print("Rows remaining:", len(df))

#Step 10: Inspect quantity and price outliers

# 13. OUTLIER DETECTION USING IQR

# Quantity outlier limits
Q1_quantity = df["quantity"].quantile(0.25)
Q3_quantity = df["quantity"].quantile(0.75)
IQR_quantity = Q3_quantity - Q1_quantity

lower_quantity = Q1_quantity - 1.5 * IQR_quantity
upper_quantity = Q3_quantity + 1.5 * IQR_quantity

quantity_outliers = df[
    (df["quantity"] < lower_quantity) |
    (df["quantity"] > upper_quantity)
]

# Unit price outlier limits
Q1_price = df["unit_price"].quantile(0.25)
Q3_price = df["unit_price"].quantile(0.75)
IQR_price = Q3_price - Q1_price

lower_price = Q1_price - 1.5 * IQR_price
upper_price = Q3_price + 1.5 * IQR_price

price_outliers = df[
    (df["unit_price"] < lower_price) |
    (df["unit_price"] > upper_price)
]

print("\n13. IQR OUTLIER ANALYSIS")
print("Quantity outliers:", len(quantity_outliers))
print("Quantity limits:", lower_quantity, "to", upper_quantity)
print("Unit price outliers:", len(price_outliers))
print("Unit price limits:", lower_price, "to", upper_price)
#Step 12: Calculate sales revenue

# 14. CALCULATE TOTAL SALES AMOUNT

df["total_amount"] = df["quantity"] * df["unit_price"]

print("\n14. TOTAL SALES AMOUNT")
print(df["total_amount"].describe())

print("\nTOTAL REVENUE:")
print(round(df["total_amount"].sum(), 2))
# 15. SAVE CLEANED DATASET

output_file = "Data/Cleaned/online_retail_cleaned.csv"

df.to_csv(output_file, index=False)

print("\n15. CLEANED DATASET SAVED SUCCESSFULLY")
print("File location:", output_file)
print("Final dataset shape:", df.shape)