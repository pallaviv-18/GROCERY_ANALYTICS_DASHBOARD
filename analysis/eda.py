"""Create at least four meaningful Matplotlib/Seaborn visualizations."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "dataset" / "cleaned_data.csv", parse_dates=["Date"])
out = ROOT / "visualizations"
out.mkdir(exist_ok=True)
sns.set_theme(style="whitegrid")

def save(name):
    plt.tight_layout()
    plt.savefig(out / name, dpi=150, bbox_inches="tight")
    plt.close()

top = df.groupby("Product_Name")["Quantity"].sum().nlargest(10).sort_values()
top.plot(kind="barh", title="Top Products by Units Sold", xlabel="Units sold")
save("top_products.png")

daily = df.groupby("Date")["Total_Sales"].sum()
daily.plot(figsize=(10,4), title="Daily Revenue", ylabel="Revenue")
save("daily_revenue.png")

cat = df.groupby("Category")["Total_Sales"].sum().sort_values(ascending=False)
cat.plot(kind="pie", autopct="%1.1f%%", title="Revenue Share by Category", ylabel="")
save("category_revenue.png")

if "Stock" in df.columns:
    stock = df.groupby("Product_Name")["Stock"].mean().sort_values()
    stock.plot(kind="barh", title="Average Available Stock", xlabel="Stock units")
    save("inventory_stock.png")

if "channel" in df.columns:
    channel = df.assign(Total_Sales=df["Quantity"] * df["Unit_Price"]).groupby("channel")["Total_Sales"].sum().sort_values()
    channel.plot(kind="barh", figsize=(9,4), title="Revenue by Sales Channel", xlabel="Revenue")
    save("channel_revenue.png")

if "region" in df.columns:
    region = df.assign(Total_Sales=df["Quantity"] * df["Unit_Price"]).groupby("region")["Total_Sales"].sum().sort_values()
    region.plot(kind="barh", figsize=(9,4), title="Revenue by Region", xlabel="Revenue")
    save("region_revenue.png")

monthly = df.assign(Month=df["Date"].dt.to_period("M").astype(str)).groupby("Month")["Total_Sales"].sum()
monthly.plot(marker="o", figsize=(10,4), title="Monthly Revenue", ylabel="Revenue")
plt.xticks(rotation=45)
save("monthly_revenue.png")

print("Charts saved in visualizations/")
