-- =========================================
-- E-COMMERCE SALES ANALYSIS
-- Database: ecommerce_analysis
-- Table: sales
-- =========================================

USE ecommerce_analysis;

-- 1. View all records
SELECT *
FROM sales
LIMIT 10;

-- 2. Total number of records
SELECT COUNT(*) AS total_records
FROM sales;

-- 3. Total revenue
SELECT ROUND(SUM(Sales), 2) AS total_revenue
FROM sales;

-- 4. Total orders
SELECT COUNT(DISTINCT Invoice) AS total_orders
FROM sales;

-- 5. Total products sold
SELECT SUM(Quantity) AS total_quantity
FROM sales;

-- 6. Total unique customers
SELECT COUNT(DISTINCT `Customer ID`) AS total_customers
FROM sales;

-- =========================================
-- SALES ANALYSIS
-- =========================================

-- 7. Revenue by country
SELECT
    Country,
    ROUND(SUM(Sales), 2) AS total_revenue
FROM sales
GROUP BY Country
ORDER BY total_revenue DESC;


-- 8. Monthly revenue
SELECT
    YEAR(InvoiceDate) AS sales_year,
    MONTH(InvoiceDate) AS sales_month,
    ROUND(SUM(Sales), 2) AS monthly_revenue
FROM sales
GROUP BY YEAR(InvoiceDate), MONTH(InvoiceDate)
ORDER BY sales_year, sales_month;


-- 9. Yearly revenue
SELECT
    YEAR(InvoiceDate) AS sales_year,
    ROUND(SUM(Sales), 2) AS yearly_revenue
FROM sales
GROUP BY YEAR(InvoiceDate)
ORDER BY sales_year;


-- 10. Average Order Value
SELECT
    ROUND(
        SUM(Sales) / COUNT(DISTINCT Invoice),
        2
    ) AS average_order_value
FROM sales;


-- 11. Top 10 products by revenue
SELECT
    Description,
    ROUND(SUM(Sales), 2) AS total_revenue
FROM sales
GROUP BY Description
ORDER BY total_revenue DESC
LIMIT 10;


-- 12. Top 10 customers by revenue
SELECT
    `Customer ID`,
    ROUND(SUM(Sales), 2) AS total_revenue
FROM sales
WHERE `Customer ID` IS NOT NULL
GROUP BY `Customer ID`
ORDER BY total_revenue DESC
LIMIT 10;

-- =========================================
-- ADVANCED SQL ANALYSIS
-- =========================================

-- 13. Subquery: Customers earning more than average revenue
SELECT
    `Customer ID`,
    SUM(Sales) AS total_revenue
FROM sales
WHERE `Customer ID` IS NOT NULL
GROUP BY `Customer ID`
HAVING SUM(Sales) > (
    SELECT AVG(customer_revenue)
    FROM (
        SELECT SUM(Sales) AS customer_revenue
        FROM sales
        WHERE `Customer ID` IS NOT NULL
        GROUP BY `Customer ID`
    ) AS customer_totals
)
ORDER BY total_revenue DESC;


-- 14. CTE: Monthly revenue analysis
WITH monthly_sales AS (
    SELECT
        YEAR(InvoiceDate) AS sales_year,
        MONTH(InvoiceDate) AS sales_month,
        SUM(Sales) AS revenue
    FROM sales
    GROUP BY YEAR(InvoiceDate), MONTH(InvoiceDate)
)
SELECT
    sales_year,
    sales_month,
    ROUND(revenue, 2) AS monthly_revenue
FROM monthly_sales
ORDER BY sales_year, sales_month;


-- 15. Window Function: Rank customers by revenue
SELECT
    `Customer ID`,
    ROUND(SUM(Sales), 2) AS total_revenue,
    RANK() OVER (
        ORDER BY SUM(Sales) DESC
    ) AS revenue_rank
FROM sales
WHERE `Customer ID` IS NOT NULL
GROUP BY `Customer ID`;


-- 16. ROW_NUMBER: Rank products by revenue
SELECT
    Description,
    ROUND(SUM(Sales), 2) AS total_revenue,
    ROW_NUMBER() OVER (
        ORDER BY SUM(Sales) DESC
    ) AS product_rank
FROM sales
GROUP BY Description;


-- 17. DENSE_RANK: Rank countries by revenue
SELECT
    Country,
    ROUND(SUM(Sales), 2) AS total_revenue,
    DENSE_RANK() OVER (
        ORDER BY SUM(Sales) DESC
    ) AS country_rank
FROM sales
GROUP BY Country;


-- 18. LAG: Compare monthly revenue with previous month
WITH monthly_sales AS (
    SELECT
        YEAR(InvoiceDate) AS sales_year,
        MONTH(InvoiceDate) AS sales_month,
        SUM(Sales) AS revenue
    FROM sales
    GROUP BY YEAR(InvoiceDate), MONTH(InvoiceDate)
),
revenue_comparison AS (
    SELECT
        sales_year,
        sales_month,
        revenue,
        LAG(revenue) OVER (
            ORDER BY sales_year, sales_month
        ) AS previous_month_revenue
    FROM monthly_sales
)
SELECT
    sales_year,
    sales_month,
    ROUND(revenue, 2) AS current_revenue,
    ROUND(previous_month_revenue, 2) AS previous_revenue
FROM revenue_comparison
ORDER BY sales_year, sales_month;