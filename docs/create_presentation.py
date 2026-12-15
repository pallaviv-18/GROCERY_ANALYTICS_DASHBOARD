from pathlib import Path
import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "dataset" / "cleaned_data.csv")

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)


def add_slide(title, bullets):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    body = slide.placeholders[1].text_frame
    body.clear()
    for index, text in enumerate(bullets):
        paragraph = body.paragraphs[0] if index == 0 else body.add_paragraph()
        paragraph.text = text
        paragraph.level = 0
        paragraph.font.size = Pt(20)
    return slide


add_slide("Grocery Store Sales & Inventory Analytics", [
    "FDE Mini Project",
    "Team leader: Karishma",
    "Members: Jayanthi, Pallavi, Madhurya",
])
add_slide("Problem Statement and Objectives", [
    "Understand sales, product demand and inventory performance.",
    "Clean and validate the grocery transaction dataset.",
    "Identify revenue trends, top products and low-stock items.",
])
add_slide("Dataset", [
    "Format: CSV; records in the final cleaned dataset: " + str(len(df)),
    "Columns: Date, Product ID, Product Name, Category, Quantity, Unit Price, Stock and Supplier.",
    "Important: the workspace currently includes synthetic demonstration data.",
])
add_slide("Data Dictionary", [
    "Date: transaction date",
    "Product_ID / Product_Name: product identifiers",
    "Category: product category",
    "Quantity / Unit_Price: quantity and price",
    "Stock: available inventory",
    "Total_Sales: Quantity multiplied by Unit_Price",
])
add_slide("Data Quality Issues and Cleaning", [
    "Removed duplicate records.",
    "Normalized text, dates and numeric fields.",
    "Handled missing values with median or meaningful defaults.",
    "Clipped negative quantity and stock values.",
    "Flagged IQR-based quantity and stock outliers for review.",
])
add_slide("Methodology", [
    "Preprocess with Pandas.",
    "Create EDA charts with Matplotlib and Seaborn.",
    "Load cleaned records into SQLite.",
    "Expose insights through Flask JSON APIs.",
    "Render charts and tables in a responsive dashboard.",
])
add_slide("Key Metrics", [
    "Total revenue: " + str(round(df["Total_Sales"].sum(), 2)),
    "Units sold: " + str(int(df["Quantity"].sum())),
    "Transactions: " + str(len(df)),
    "Unique products: " + str(df["Product_ID"].nunique()),
])
add_slide("Visualizations", [
    "Top products by units sold",
    "Daily and monthly revenue trends",
    "Revenue share by category",
    "Average available stock",
    "All charts are also available in visualizations/ and on the web dashboard.",
])
add_slide("SQLite and SQL Insights", [
    "Database table: sales",
    "At least five queries cover revenue, products, categories, dates, inventory and monthly trends.",
    "SQL files are maintained in database/queries.sql.",
])
add_slide("Web Application Architecture", [
    "Frontend: HTML, CSS, JavaScript and Chart.js",
    "Backend: Flask",
    "Database: SQLite",
    "APIs: dashboard totals, trends, categories, inventory, insights and transactions",
])
add_slide("Results and Limitations", [
    "The dashboard provides an end-to-end retail analytics workflow.",
    "The synthetic data must be replaced with a verified Kaggle dataset before final reporting.",
    "Findings should not be presented as real business conclusions until real data is used.",
])
add_slide("Conclusion and Future Scope", [
    "The project demonstrates cleaning, SQL, visualization and web integration.",
    "Future work: demand forecasting, stock replenishment alerts and role-based reporting.",
    "Deploy the final application after replacing and validating the dataset.",
])   

output = ROOT / "docs" / "Grocery_Store_Analytics_Project.pptx"
prs.save(output)
print(output)
