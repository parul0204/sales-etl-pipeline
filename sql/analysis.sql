
-- =========================================
-- SALES DATA ANALYSIS
-- =========================================

-- 1. Total Sales Revenue
SELECT
    ROUND(SUM(total_amount), 2) AS total_revenue
FROM sales;


-- 2. Total Number of Orders
SELECT
    COUNT(*) AS total_orders
FROM sales;


-- 3. Average Order Value
SELECT
    ROUND(AVG(total_amount), 2) AS average_order_value
FROM sales;


-- 4. Top 10 Customers by Revenue
SELECT
    customer_id,
    ROUND(SUM(total_amount), 2) AS total_spent
FROM sales
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10;


-- 5. Top 10 Products by Revenue
SELECT
    product_id,
    ROUND(SUM(total_amount), 2) AS total_revenue
FROM sales
GROUP BY product_id
ORDER BY total_revenue DESC
LIMIT 10;


-- 6. Monthly Revenue Analysis
SELECT
    strftime('%Y-%m', order_date) AS sales_month,
    ROUND(SUM(total_amount), 2) AS monthly_revenue
FROM sales
GROUP BY sales_month
ORDER BY sales_month;


-- 7. Payment Method Analysis
SELECT
    payment_method,
    COUNT(*) AS total_orders,
    ROUND(SUM(total_amount), 2) AS revenue
FROM sales
GROUP BY payment_method
ORDER BY total_orders DESC;


-- 8. Daily Sales Analysis
SELECT
    DATE(order_date) AS order_day,
    ROUND(SUM(total_amount), 2) AS daily_revenue
FROM sales
GROUP BY order_day
ORDER BY order_day;
