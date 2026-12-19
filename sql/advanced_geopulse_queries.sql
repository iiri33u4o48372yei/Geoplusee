-- GeoPulse: Advanced Retail Analytics Queries

-- 1. Total number of records
SELECT COUNT(*) AS total_records
FROM geopulse_retail_mobility;

-- 2. Total revenue
SELECT SUM(revenue) AS total_revenue
FROM geopulse_retail_mobility;

-- 3. Average sales
SELECT AVG(revenue) AS average_revenue
FROM geopulse_retail_mobility;

-- 4. Area-wise revenue
SELECT
    area,
    SUM(revenue) AS total_revenue
FROM geopulse_retail_mobility
GROUP BY area
ORDER BY total_revenue DESC;

-- 5. Category-wise sales
SELECT
    category,
    SUM(revenue) AS category_revenue
FROM geopulse_retail_mobility
GROUP BY category
ORDER BY category_revenue DESC;

-- 6. Top performing areas
SELECT
    area,
    COUNT(*) AS total_transactions
FROM geopulse_retail_mobility
GROUP BY area
ORDER BY total_transactions DESC
LIMIT 5;

-- 7. Daily revenue
SELECT
    date,
    SUM(revenue) AS daily_revenue
FROM geopulse_retail_mobility
GROUP BY date
ORDER BY date;

-- 8. Customer activity by hour
SELECT
    hour,
    COUNT(*) AS customer_activity
FROM geopulse_retail_mobility
GROUP BY hour
ORDER BY hour;

-- 9. Category transaction count
SELECT
    category,
    COUNT(*) AS transaction_count
FROM geopulse_retail_mobility
GROUP BY category;

-- 10. Highest revenue transaction
SELECT *
FROM geopulse_retail_mobility
ORDER BY revenue DESC
LIMIT 1;
