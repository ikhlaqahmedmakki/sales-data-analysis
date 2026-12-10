-- Query 1: Revenue by region
SELECT c.region, ROUND(SUM(o.revenue), 2) AS total_revenue
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.region
ORDER BY total_revenue DESC;

-- Query 2: Top 5 products by revenue
SELECT p.product_name, ROUND(SUM(o.revenue), 2) AS total_revenue
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_revenue DESC
LIMIT 5;

-- Query 3: Monthly revenue trend
SELECT SUBSTR(o.order_date, 1, 7) AS month, ROUND(SUM(o.revenue), 2) AS total_revenue
FROM orders o
GROUP BY month
ORDER BY month ASC;

-- Query 4: Average order value
SELECT ROUND(AVG(o.revenue), 2) AS average_order_value
FROM orders o;

-- Query 5: Discount impact (Revenue by discount level)
SELECT o.discount, ROUND(SUM(o.revenue), 2) AS total_revenue, COUNT(o.order_id) AS order_count
FROM orders o
GROUP BY o.discount
ORDER BY o.discount ASC;

-- Query 6: Payment method share
SELECT o.payment_method, COUNT(o.order_id) AS transaction_count, ROUND(SUM(o.revenue), 2) AS total_revenue
FROM orders o
GROUP BY o.payment_method
ORDER BY total_revenue DESC;
