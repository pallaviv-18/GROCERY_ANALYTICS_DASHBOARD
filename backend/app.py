import os
from pathlib import Path
import sqlite3
from flask import Flask, jsonify, render_template
ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "database" / "grocery_store.db"
app = Flask(__name__, template_folder="../frontend/templates", static_folder="../frontend/static")

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

def query(sql, params=()):
    if not DB.exists():
        raise RuntimeError("Database not found. Run preprocessing/data_cleaning.py and database/load_database.py first.")
    with sqlite3.connect(DB) as con:
        con.row_factory = sqlite3.Row
        return [dict(r) for r in con.execute(sql, params).fetchall()]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/dashboard")
def dashboard():
    totals = query("""SELECT ROUND(SUM(Total_Sales),2) revenue,
        SUM(Quantity) units, COUNT(*) transactions,
        COUNT(DISTINCT Product_ID) products FROM sales""")[0]
    low_stock = query("""SELECT Product_Name, MAX(Stock) stock FROM sales
        GROUP BY Product_ID, Product_Name HAVING MAX(Stock) < 20
        ORDER BY stock LIMIT 10""") if "Stock" in [r["name"] for r in query("PRAGMA table_info(sales)")] else []
    return jsonify({"totals": totals, "low_stock": low_stock})

@app.route("/api/top-products")
def top_products():
    return jsonify(query("""SELECT Product_Name name, SUM(Quantity) quantity
        FROM sales GROUP BY Product_Name ORDER BY quantity DESC LIMIT 10"""))

@app.route("/api/daily-sales")
def daily_sales():
    return jsonify(query("""SELECT Date date, ROUND(SUM(Total_Sales),2) revenue
        FROM sales GROUP BY Date ORDER BY Date"""))

@app.route("/api/categories")
def categories():
    return jsonify(query("""SELECT Category name, ROUND(SUM(Total_Sales),2) revenue
        FROM sales GROUP BY Category ORDER BY revenue DESC"""))

@app.route("/api/inventory")
def inventory():
    cols = [r["name"] for r in query("PRAGMA table_info(sales)")]
    if "Stock" not in cols:
        return jsonify([])
    return jsonify(query("""SELECT Product_Name name, MAX(Stock) stock
        FROM sales GROUP BY Product_ID, Product_Name ORDER BY stock"""))

@app.route("/api/insights")
def insights():
    return jsonify({
        "top_category": query("""SELECT Category name, ROUND(SUM(Total_Sales), 2) value
            FROM sales GROUP BY Category ORDER BY value DESC LIMIT 1""")[0],
        "top_product": query("""SELECT Product_Name name, SUM(Quantity) value
            FROM sales GROUP BY Product_Name ORDER BY value DESC LIMIT 1""")[0],
        "peak_day": query("""SELECT Date name, ROUND(SUM(Total_Sales), 2) value
            FROM sales GROUP BY Date ORDER BY value DESC LIMIT 1""")[0],
        "outliers": query("""SELECT COUNT(*) value FROM sales
            WHERE Quantity_Outlier_Flag = 1""")[0] if "Quantity_Outlier_Flag" in
            [r["name"] for r in query("PRAGMA table_info(sales)")]
            else {"value": 0}
    })

@app.route("/api/transactions")
def transactions():
    return jsonify(query("""SELECT Date, Product_Name, Category, Quantity, Unit_Price,
        ROUND(Total_Sales, 2) AS Total_Sales
        FROM sales ORDER BY Date DESC, Total_Sales DESC LIMIT 25"""))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
