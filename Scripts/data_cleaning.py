
import pandas as pd
import numpy as np
import os

# 1. LOAD RAW DATASET
input_file = "Data/Raw/online_retail_50000_raw.csv"
df = pd.read_csv(input_file, encoding="latin1")

print("=" * 55)
print("ONLINE RETAIL DATA CLEANING")
print("=" * 55)

print("\n1. ORIGINAL DATASET SHAPE")
print(df.shape)

# 2. CHECK ORIGINAL DATA QUALITY
print("\n2. MISSING VALUES BEFORE CLEANING")
print(df.isnull().sum())

print("\n3. DUPLICATES BEFORE CLEANING")
print(df.duplicated().sum())

# 3. REMOVE EXACT DUPLICATES
df.drop_duplicates(inplace=True)

print("\n4. DUPLICATES AFTER REMOVAL")
print(df.duplicated().sum())

# 4. HANDLE MISSING VALUES
df["Description"] = df["Description"].fillna("Unknown Product")
df["CustomerID"] = df["CustomerID"].fillna(0)

print("\n5. MISSING VALUES AFTER HANDLING")
print(df.isnull().sum())

# 5. STANDARDIZE COLUMN NAMES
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

# 6. CONVERT DATA TYPES
df["invoice_date"] = pd.to_datetime(
    df["invoice_date"], errors="coerce"
)
df["customer_id"] = df["customer_id"].astype("int64")
df["quantity"] = df["quantity"].astype("int64")
df["unit_price"] = df["unit_price"].astype("float64")

print("\n6. UPDATED DATA TYPES")
print(df.dtypes)

# 7. INSPECT UNUSUAL VALUES
print("\n7. NEGATIVE QUANTITIES")
print((df["quantity"] < 0).sum())

print("\n8. ZERO OR NEGATIVE PRICES")
print((df["unit_price"] <= 0).sum())

print("\n9. ZERO PRICE EXAMPLES")
print(df[df["unit_price"] == 0].head(10))

print("\n10. NEGATIVE PRICE EXAMPLES")
print(df[df["unit_price"] < 0].head(10))

print("\n11. ZERO QUANTITY ROWS")
print((df["quantity"] == 0).sum())

print("\nINSPECTION COMPLETED")
# 12. REMOVE ZERO-PRICE RECORDS

before_removal = len(df)

df = df[df["unit_price"] > 0].copy()

removed_rows = before_removal - len(df)

print("\n12. ZERO-PRICE RECORDS REMOVED")
print("Rows removed:", removed_rows)
print("Rows remaining:", len(df))

# 13. IQR OUTLIER ANALYSIS

Q1_quantity = df["quantity"].quantile(0.25)
Q3_quantity = df["quantity"].quantile(0.75)
IQR_quantity = Q3_quantity - Q1_quantity

lower_quantity = Q1_quantity - 1.5 * IQR_quantity
upper_quantity = Q3_quantity + 1.5 * IQR_quantity

quantity_outliers = df[
    (df["quantity"] < lower_quantity) |
    (df["quantity"] > upper_quantity)
]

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


# 14. CALCULATE TOTAL SALES AMOUNT

df["total_amount"] = df["quantity"] * df["unit_price"]

print("\n14. TOTAL SALES AMOUNT")
print(df["total_amount"].describe())

print("\nTOTAL REVENUE:")
print(round(df["total_amount"].sum(), 2))


# 15. SAVE CLEANED DATASET

output_file = "Data/Cleaned/online_retail_cleaned.csv"

os.makedirs("Data/Cleaned", exist_ok=True)

df.to_csv(output_file, index=False)

print("\n15. CLEANED DATASET SAVED SUCCESSFULLY")
print("File location:", output_file)
print("Final dataset shape:", df.shape)