-- =====================================
-- SALES ANALYTICS DASHBOARD SQL QUERIES
-- =====================================


-- 1. Total Revenue
SELECT 
    SUM(sales) AS total_revenue
FROM sales;


-- 2. Total Profit
SELECT 
    SUM(profit) AS total_profit
FROM sales;


-- 3. Total Orders
SELECT 
    COUNT(order_id) AS total_orders
FROM sales;


-- 4. Total Quantity Sold
SELECT
    SUM(quantity) AS total_quantity
FROM sales;


-- 5. Category Wise Sales
SELECT
    category,
    SUM(sales) AS total_sales
FROM sales
GROUP BY category
ORDER BY total_sales DESC;


-- 6. Region Wise Performance
SELECT
    region,
    SUM(sales) AS revenue,
    SUM(profit) AS profit
FROM sales
GROUP BY region
ORDER BY revenue DESC;


-- 7. Top 10 Products by Sales
SELECT
    product_name,
    SUM(sales) AS total_sales
FROM sales
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 10;


-- 8. Top 10 Profitable Products
SELECT
    product_name,
    SUM(profit) AS total_profit
FROM sales
GROUP BY product_name
ORDER BY total_profit DESC
LIMIT 10;


-- 9. Monthly Sales Trend
SELECT
    EXTRACT(MONTH FROM order_date) AS month,
    SUM(sales) AS monthly_sales
FROM sales
GROUP BY month
ORDER BY month;


-- 10. Year Wise Sales
SELECT
    EXTRACT(YEAR FROM order_date) AS year,
    SUM(sales) AS yearly_sales
FROM sales
GROUP BY year
ORDER BY year;


-- 11. Customer Analysis
SELECT
    customer_name,
    SUM(sales) AS customer_revenue,
    SUM(profit) AS customer_profit
FROM sales
GROUP BY customer_name
ORDER BY customer_revenue DESC
LIMIT 10;


-- 12. Average Order Value
SELECT
    AVG(sales) AS average_order_value
FROM sales;


-- 13. Discount Impact on Profit
SELECT
    discount,
    AVG(profit) AS average_profit
FROM sales
GROUP BY discount
ORDER BY discount;


-- 14. Loss Making Products
SELECT
    product_name,
    SUM(profit) AS loss
FROM sales
GROUP BY product_name
HAVING SUM(profit) < 0
ORDER BY loss;


-- 15. Best Performing Category and Region Combination
SELECT
    category,
    region,
    SUM(sales) AS revenue
FROM sales
GROUP BY category, region
ORDER BY revenue DESC;