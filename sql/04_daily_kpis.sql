SELECT
    DATE(event_time) AS event_date,

    COUNT(DISTINCT user_id) AS daily_active_users,

    COUNT(DISTINCT user_session) AS total_sessions,

    SUM(event_type = 'view') AS total_views,

    SUM(event_type = 'cart') AS total_cart_events,

    SUM(event_type = 'purchase') AS total_purchases,

    COUNT(DISTINCT CASE
        WHEN event_type = 'purchase'
        THEN user_id
    END) AS paying_users,

    ROUND(SUM(CASE
        WHEN event_type = 'purchase'
        THEN price
        ELSE 0
    END), 2) AS daily_revenue,

    ROUND(
        100.0 * COUNT(DISTINCT CASE
            WHEN event_type = 'purchase'
            THEN user_session
        END) / NULLIF(COUNT(DISTINCT user_session), 0),
        2
    ) AS session_conversion_rate

FROM events
GROUP BY DATE(event_time)
ORDER BY event_date;