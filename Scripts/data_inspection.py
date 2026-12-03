
import pandas as pd

# Load the original Online Retail dataset
file_path = "Data/Raw/online_retail.csv"

df = pd.read_csv(file_path, encoding="latin1")

print("=" * 55)
print("ONLINE RETAIL DATASET - INITIAL INSPECTION")
print("=" * 55)

print("\n1. DATASET SHAPE")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n2. COLUMN NAMES")
print(df.columns.tolist())

print("\n3. FIRST FIVE RECORDS")
print(df.head())

print("\n4. DATASET INFORMATION")
df.info()

print("\n5. MISSING VALUES")
print(df.isnull().sum())

print("\n6. DUPLICATE RECORDS")
print("Duplicate rows:", df.duplicated().sum())

print("\n7. DATA TYPES")
print(df.dtypes)

print("\nINSPECTION COMPLETED")
