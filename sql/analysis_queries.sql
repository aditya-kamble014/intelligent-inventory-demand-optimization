-- Intelligent Inventory & Demand Optimization System
-- SQL Query Documentation

-- 1. Total Sales
SELECT SUM("Sales Amount") AS Total_Sales
FROM sales;

-- 2. Total Quantity Sold
SELECT SUM("Qty Sold") AS Total_Quantity_Sold
FROM sales;

-- 3. Top 5 Products by Quantity Sold
SELECT
    "Product No",
    SUM("Qty Sold") AS Total_Quantity
FROM sales
GROUP BY "Product No"
ORDER BY Total_Quantity DESC
LIMIT 5;

-- 4. Monthly Sales Analysis
SELECT
    strftime('%Y-%m', "Transaction Date") AS Sales_Month,
    SUM("Sales Amount") AS Monthly_Sales
FROM sales
GROUP BY Sales_Month
ORDER BY Sales_Month;

-- 5. Product-wise Available Inventory
SELECT
    "Product No",
    SUM("Qty on hand") AS Available_Stock
FROM inventory
GROUP BY "Product No"
ORDER BY Available_Stock DESC;

-- 6. Product-wise Sales and Inventory
SELECT
    s."Product No",
    SUM(s."Qty Sold") AS Total_Sales_Quantity,
    i.Available_Stock
FROM sales s
JOIN (
    SELECT
        "Product No",
        SUM("Qty on hand") AS Available_Stock
    FROM inventory
    GROUP BY "Product No"
) i
ON s."Product No" = i."Product No"
GROUP BY s."Product No", i.Available_Stock;
