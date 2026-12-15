from pathlib import Path
import sqlite3
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
csv_path = ROOT / "dataset" / "cleaned_data.csv"
db_path = ROOT / "database" / "grocery_store.db"
df = pd.read_csv(csv_path)
with sqlite3.connect(db_path) as conn:
    df.to_sql("sales", conn, if_exists="replace", index=False)
    conn.execute("CREATE INDEX IF NOT EXISTS idx_sales_date ON sales(Date)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_sales_product ON sales(Product_ID)")
print(f"Loaded {len(df)} rows into {db_path}")
