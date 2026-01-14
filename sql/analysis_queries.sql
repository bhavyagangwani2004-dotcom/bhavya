-- 1. Demand & Revenue by City
SELECT city,
       COUNT(order_id) AS total_orders,
       SUM(order_value) AS total_revenue
FROM food_orders
GROUP BY city
ORDER BY total_revenue DESC;

-- 2. Average Order Value (AOV)
SELECT city,
       ROUND(AVG(order_value), 2) AS avg_order_value
FROM food_orders
GROUP BY city
ORDER BY avg_order_value DESC;

-- 3. Monthly Order Trend
SELECT substr(order_date, 1, 7) AS month,
       COUNT(order_id) AS total_orders
FROM food_orders
GROUP BY month
ORDER BY month;

-- 4. Repeat Customers
SELECT customer_id,
       COUNT(order_id) AS order_count
FROM food_orders
GROUP BY customer_id
HAVING COUNT(order_id) >= 3;

-- 5. Revenue Estimation for Market Sizing
SELECT city,
       COUNT(order_id) * AVG(order_value) AS estimated_monthly_revenue
FROM food_orders
GROUP BY city
ORDER BY estimated_monthly_revenue DESC;
