
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Load dataset
file_path = BASE_DIR / "data" / "raw" / "DataCoSupplyChainDataset.csv"

df = pd.read_csv(file_path, encoding="latin1")

# 1. Dataset dimensions
print("\n--- DATASET SHAPE ---")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Column names
print("\n--- COLUMN NAMES ---")
for col in df.columns:
    print(col)

# 3. Data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# 4. Missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum().sort_values(ascending=False).head(15))

# 5. Exact duplicate rows
print("\n--- EXACT DUPLICATES ---")
print("Duplicate rows:", df.duplicated().sum())

# 6. Order-level information
print("\n--- ORDER ANALYSIS ---")
print("Total records:", len(df))
print("Unique Order IDs:", df["Order Id"].nunique())
print("Unique Order Items:", df["Order Item Id"].nunique())

# 7. Order status distribution
print("\n--- ORDER STATUS ---")
print(df["Order Status"].value_counts())

# 8. Safe sample columns
print("\n--- SAMPLE RECORDS ---")
print(df[[
    "Order Id",
    "Order Status",
    "Days for shipping (real)",
    "Days for shipment (scheduled)",
    "Delivery Status",
    "Shipping Mode",
    "Market"
]].head())
