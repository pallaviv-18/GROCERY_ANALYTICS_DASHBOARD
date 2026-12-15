-- 1. Top 5 products by quantity sold
SELECT Product_Name, SUM(Quantity) AS Units_Sold
FROM sales GROUP BY Product_Name ORDER BY Units_Sold DESC LIMIT 5;

-- 2. Total revenue
SELECT ROUND(SUM(Total_Sales), 2) AS Total_Revenue FROM sales;

-- 3. Daily revenue
SELECT Date, ROUND(SUM(Total_Sales), 2) AS Daily_Revenue
FROM sales GROUP BY Date ORDER BY Date;

-- 4. Category-wise revenue
SELECT Category, ROUND(SUM(Total_Sales), 2) AS Revenue
FROM sales GROUP BY Category ORDER BY Revenue DESC;

-- 5. Low stock products (threshold is configurable; example uses 20)
SELECT Product_Name, MAX(Stock) AS Available_Stock
FROM sales GROUP BY Product_ID, Product_Name
HAVING MAX(Stock) < 20 ORDER BY Available_Stock;

-- 6. Monthly revenue
SELECT substr(Date, 1, 7) AS Month, ROUND(SUM(Total_Sales), 2) AS Revenue
FROM sales GROUP BY Month ORDER BY Month;

-- 7. Revenue by sales channel
SELECT channel, ROUND(SUM(Total_Sales), 2) AS Revenue
FROM sales GROUP BY channel ORDER BY Revenue DESC;

-- 8. Revenue by region
SELECT region, ROUND(SUM(Total_Sales), 2) AS Revenue
FROM sales GROUP BY region ORDER BY Revenue DESC;

-- 9. Average units sold and stock by pack type
SELECT pack_type,
       ROUND(AVG(Quantity), 2) AS Avg_Units_Sold,
       ROUND(AVG(Stock), 2) AS Avg_Stock
FROM sales GROUP BY pack_type;

-- 10. Promotion impact
SELECT promotion_flag,
       ROUND(AVG(Quantity), 2) AS Avg_Units_Sold,
       ROUND(SUM(Total_Sales), 2) AS Revenue
FROM sales GROUP BY promotion_flag;

-- 11. Delivery performance
SELECT delivery_days,
       ROUND(AVG(Quantity), 2) AS Avg_Units_Sold
FROM sales GROUP BY delivery_days ORDER BY delivery_days;
