-- SQL Analytical Queries for Sales Analytics Dashboard
-- Designed to run on PostgreSQL, MySQL, SQLite, or Snowflake databases.

-- =====================================================================
-- 1. TOTAL SALES
-- Calculates the sum of all transaction values to get absolute revenue.
-- =====================================================================
SELECT 
    ROUND(SUM(sales), 2) AS total_revenue
FROM 
    sales_transactions;


-- =====================================================================
-- 2. TOTAL PROFIT & MARGINS
-- Calculates net profit and the overall profit margin percentage.
-- =====================================================================
SELECT 
    ROUND(SUM(profit), 2) AS total_net_profit,
    ROUND((SUM(profit) / SUM(sales)) * 100, 2) AS profit_margin_percentage
FROM 
    sales_transactions;


-- =====================================================================
-- 3. TOP PRODUCTS BY REVENUE
-- Lists the top 10 products ranked by total revenue.
-- Also shows quantity sold, profits, and average discount.
-- =====================================================================
SELECT 
    product_name,
    category,
    sub_category,
    ROUND(SUM(sales), 2) AS total_sales,
    SUM(quantity) AS total_quantity_sold,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(discount) * 100, 2) AS avg_discount_percentage
FROM 
    sales_transactions
GROUP BY 
    product_name, category, sub_category
ORDER BY 
    total_sales DESC
LIMIT 10;


-- =====================================================================
-- 4. MONTHLY SALES TREND
-- Groups transactions by year and month to display growth trajectory.
-- =====================================================================
-- Note: strftime is SQLite syntax. In PostgreSQL, use TO_CHAR(order_date, 'YYYY-MM')
-- In MySQL, use DATE_FORMAT(order_date, '%Y-%m').
-- Below is a generic ANSI SQL grouping using EXTRACT.
SELECT 
    EXTRACT(YEAR FROM order_date) AS order_year,
    EXTRACT(MONTH FROM order_date) AS order_month,
    ROUND(SUM(sales), 2) AS monthly_sales,
    ROUND(SUM(profit), 2) AS monthly_profit,
    COUNT(DISTINCT order_id) AS total_orders
FROM 
    sales_transactions
GROUP BY 
    EXTRACT(YEAR FROM order_date),
    EXTRACT(MONTH FROM order_date)
ORDER BY 
    order_year ASC,
    order_month ASC;


-- =====================================================================
-- 5. REGIONAL PERFORMANCE
-- Breaks down sales performance, volume, and profitability by territory.
-- =====================================================================
SELECT 
    region,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND((SUM(profit) / SUM(sales)) * 100, 2) AS regional_margin_percentage
FROM 
    sales_transactions
GROUP BY 
    region
ORDER BY 
    total_sales DESC;


-- =====================================================================
-- 6. CUSTOMER SEGMENTATION & ENGAGEMENT ANALYSIS
-- Groups by Customer Segment to see high-value segments,
-- then lists the Top 10 customer accounts by total revenue.
-- =====================================================================

-- Part A: Performance by Customer Segment
SELECT 
    segment,
    COUNT(DISTINCT customer_id) AS unique_customers,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(sales), 2) AS avg_order_value
FROM 
    sales_transactions
GROUP BY 
    segment
ORDER BY 
    total_sales DESC;

-- Part B: Top 10 Customer Accounts by Revenue
SELECT 
    customer_id,
    customer_name,
    segment,
    COUNT(DISTINCT order_id) AS purchase_frequency,
    ROUND(SUM(sales), 2) AS customer_lifetime_value,
    ROUND(SUM(profit), 2) AS net_profit_contribution
FROM 
    sales_transactions
GROUP BY 
    customer_id, customer_name, segment
ORDER BY 
    customer_lifetime_value DESC
LIMIT 10;
