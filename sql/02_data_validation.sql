SELECT
    MIN(event_time) AS start_date,
    MAX(event_time) AS end_date
FROM events;

SELECT
    COUNT(*) AS total_records,
    SUM(event_time IS NULL) AS missing_time,
    SUM(user_id IS NULL) AS missing_users,
    SUM(user_session IS NULL) AS missing_sessions,
    SUM(product_id IS NULL) AS missing_products,
    SUM(price IS NULL) AS missing_prices
FROM events;

SELECT
    MIN(price) AS min_price,
    MAX(price) AS max_price,
    ROUND(AVG(price), 2) AS avg_price,
    SUM(price = 0) AS zero_prices,
    SUM(price < 0) AS negative_prices
FROM events;

SELECT
    COUNT(DISTINCT user_id) AS unique_users,
    COUNT(DISTINCT user_session) AS unique_sessions,
    COUNT(DISTINCT product_id) AS unique_products,
    COUNT(DISTINCT category_id) AS unique_categories,
    COUNT(DISTINCT brand) AS unique_brands
FROM events;
