SELECT
    COUNT(*) AS total_events,
    COUNT(DISTINCT user_id) AS total_users,
    COUNT(DISTINCT user_session) AS total_sessions,
    SUM(event_type = 'view') AS total_views,
    SUM(event_type = 'cart') AS total_cart_events,
    SUM(event_type = 'purchase') AS total_purchases
FROM events;

SELECT
    ROUND(SUM(price), 2) AS total_revenue,
    COUNT(*) AS total_purchases,
    COUNT(DISTINCT user_id) AS paying_users,
    ROUND(AVG(price), 2) AS avg_purchase_event_value,
    ROUND(
        SUM(price) / COUNT(DISTINCT user_id), 2
    ) AS revenue_per_paying_user
FROM events
WHERE event_type = 'purchase';

SELECT
    COUNT(DISTINCT user_id) AS total_users,

    COUNT(DISTINCT CASE
        WHEN event_type = 'purchase'
        THEN user_id
    END) AS paying_users,

    ROUND(
        100.0 * COUNT(DISTINCT CASE
            WHEN event_type = 'purchase'
            THEN user_id
        END) / COUNT(DISTINCT user_id),
        2
    ) AS user_conversion_rate
FROM events;

SELECT
    COUNT(DISTINCT user_session) AS total_sessions,

    COUNT(DISTINCT CASE
        WHEN event_type = 'purchase'
        THEN user_session
    END) AS purchasing_sessions,

    ROUND(
        100.0 * COUNT(DISTINCT CASE
            WHEN event_type = 'purchase'
            THEN user_session
        END) / COUNT(DISTINCT user_session),
        2
    ) AS session_conversion_rate
FROM events
WHERE user_session IS NOT NULL;

SELECT
    ROUND(
        SUM(CASE
            WHEN event_type = 'purchase'
            THEN price
            ELSE 0
        END) / COUNT(DISTINCT user_id),
        2
    ) AS revenue_per_user
FROM events;