# Grocery Store Sales & Inventory Analytics

A starter FDE mini-project built with Python, Pandas, Matplotlib, Seaborn, SQLite and Flask.

## Run locally
1. Install Python 3.10+.
2. Open this folder in VS Code.
3. In terminal run:
   ```bash
   python -m venv .venv
   # Windows: .venv\\Scripts\\activate
   # macOS/Linux: source .venv/bin/activate
   pip install -r backend/requirements.txt
   python preprocessing/data_cleaning.py
   python analysis/eda.py
   python database/load_database.py
   python backend/app.py
   ```
4. Open http://127.0.0.1:5000

## Deploy on Render
1. Push this repository to GitHub.
2. In Render, select **New > Blueprint** and use this repository.
3. Render will read `render.yaml` and start the app with Gunicorn.
4. The deployed health endpoint is `/health`.

## Dataset note
`dataset/raw_data.csv` is converted from the attached Parquet dataset `batch_MI-006_2025-01-27.parquet` (189 records). The cleaning pipeline also supports legacy demo data with:
`Date, Product_ID, Product_Name, Category, Quantity, Unit_Price, Total_Sales, Stock, Supplier`.
The cleaning pipeline maps the attached column names `date`, `sku`, `brand`, `category`, `units_sold`, `price_unit`, and `stock_available` into the dashboard schema.

## Project contents
- `preprocessing/`: data validation and cleaning
- `analysis/`: EDA and Matplotlib/Seaborn chart generation
- `database/`: SQLite loading and SQL queries
- `backend/`: Flask API and web app
- `frontend/`: dashboard template, styles and JavaScript charts
- `visualizations/`: generated PNG charts

## Team task split
- Karishma: Kaggle dataset selection, project coordination, integration, PPT/submission.
- Jayanthi: preprocessing and data quality report.
- Pallavi: EDA, chart review and dashboard UI.
- Madhurya: SQLite, SQL queries and Flask API.

All members should review the full project and verify results using the actual dataset.
