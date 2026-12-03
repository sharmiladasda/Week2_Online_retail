import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# CREATE OUTPUT FOLDER
os.makedirs("outputs", exist_ok=True)

# LOAD RAW DATASET
raw_df = pd.read_csv(
    "Data/Raw/online_retail_50000_raw.csv",
    encoding="latin1"
)

# LOAD CLEANED DATASET
clean_df = pd.read_csv(
    "Data/Cleaned/online_retail_cleaned.csv",
    encoding="latin1"
)

# SET VISUAL STYLE
sns.set_theme(style="whitegrid")

# 1. MISSING VALUE HEATMAP
plt.figure(figsize=(12, 6))
sns.heatmap(raw_df.isnull(), cbar=False, yticklabels=False)
plt.title("Missing Values Before Data Cleaning")
plt.xlabel("Dataset Columns")
plt.tight_layout()
plt.savefig("outputs/missing_values_heatmap.png")
plt.close()

# 2. QUANTITY BOXPLOT
plt.figure(figsize=(10, 5))
sns.boxplot(x=clean_df["quantity"])
plt.title("Quantity Outlier Analysis")
plt.xlabel("Quantity")
plt.tight_layout()
plt.savefig("outputs/quantity_boxplot.png")
plt.close()

# 3. UNIT PRICE BOXPLOT
plt.figure(figsize=(10, 5))
sns.boxplot(x=clean_df["unit_price"])
plt.title("Unit Price Outlier Analysis")
plt.xlabel("Unit Price")
plt.tight_layout()
plt.savefig("outputs/unit_price_boxplot.png")
plt.close()

print("ALL THREE VISUALIZATIONS CREATED SUCCESSFULLY")
print("Saved in outputs folder:")
print("1. missing_values_heatmap.png")
print("2. quantity_boxplot.png")
print("3. unit_price_boxplot.png")