"""Clean the source CSV and save cleaned_data.csv."""
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / "dataset" / "raw_data.csv"
target = ROOT / "dataset" / "cleaned_data.csv"

df = pd.read_csv(source)
df.columns = df.columns.str.strip()

parquet_aliases = {
    "date": "Date",
    "sku": "Product_ID",
    "category": "Category",
    "units_sold": "Quantity",
    "price_unit": "Unit_Price",
    "stock_available": "Stock",
    "brand": "Supplier",
}
df.rename(columns=parquet_aliases, inplace=True)
if "Product_Name" not in df.columns:
    if "segment" in df.columns:
        df["Product_Name"] = df["Supplier"].fillna("Unknown").astype(str).str.strip() + " " + df["segment"].fillna("").astype(str).str.strip()
    elif "Supplier" in df.columns:
        df["Product_Name"] = df["Supplier"].astype(str)
    else:
        df["Product_Name"] = df["Product_ID"].astype(str)

required = ["Date", "Product_ID", "Product_Name", "Category", "Quantity", "Unit_Price"]
missing_cols = [c for c in required if c not in df.columns]
if missing_cols:
    raise ValueError(f"Dataset is missing required columns: {missing_cols}. Map your Kaggle columns first.")

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
for col in ["Quantity", "Unit_Price", "Stock"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.drop_duplicates()
df["Product_Name"] = df["Product_Name"].astype("string").str.strip().str.title()
df["Category"] = df["Category"].astype("string").str.strip().str.title()
df = df.dropna(subset=["Date", "Product_ID", "Product_Name", "Category"])
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median()).clip(lower=0)
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median()).clip(lower=0)
if "Stock" in df.columns:
    df["Stock"] = df["Stock"].fillna(df["Stock"].median()).clip(lower=0)
if "Supplier" not in df.columns:
    df["Supplier"] = "Unknown"
df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

# Flag extreme values for review rather than blindly deleting legitimate bulk orders.
q1, q3 = df["Quantity"].quantile([0.25, 0.75])
iqr = q3 - q1
df["Quantity_Outlier_Flag"] = (df["Quantity"] < q1 - 1.5*iqr) | (df["Quantity"] > q3 + 1.5*iqr)
if "Stock" in df.columns:
    stock_q1, stock_q3 = df["Stock"].quantile([0.25, 0.75])
    stock_iqr = stock_q3 - stock_q1
    df["Stock_Outlier_Flag"] = (df["Stock"] < stock_q1 - 1.5*stock_iqr) | (df["Stock"] > stock_q3 + 1.5*stock_iqr)

df.to_csv(target, index=False)
print(f"Saved {len(df)} cleaned rows to {target}")
print("Missing values after cleaning:\n", df.isna().sum())
print("Quantity outliers flagged:", int(df["Quantity_Outlier_Flag"].sum()))
