CREATE TABLE session_summary AS
SELECT
    user_session,
    user_id,

    MIN(event_time) AS session_start,
    MAX(event_time) AS session_end,

    COUNT(*) AS total_events,

    SUM(event_type = 'view') AS view_count,
    SUM(event_type = 'cart') AS cart_count,
    SUM(event_type = 'purchase') AS purchase_count,

    MAX(event_type = 'view') AS has_view,
    MAX(event_type = 'cart') AS has_cart,
    MAX(event_type = 'purchase') AS has_purchase,

    SUM(CASE
        WHEN event_type = 'purchase'
        THEN price
        ELSE 0
    END) AS session_revenue

FROM events
WHERE user_session IS NOT NULL
    AND user_id IS NOT NULL
GROUP BY user_session, user_id;

SELECT COUNT(*) AS total_sessions
FROM session_summary;

SELECT *
FROM session_summary
LIMIT 5;

SELECT
    COUNT(*) AS total_sessions,

    SUM(has_view) AS view_sessions,

    SUM(has_cart) AS cart_sessions,

    SUM(has_purchase) AS purchase_sessions,

    SUM(has_view = 1 AND has_cart = 1)
        AS view_and_cart_sessions,

    SUM(has_view = 1
        AND has_cart = 1
        AND has_purchase = 1)
        AS all_three_stage_sessions,

    SUM(has_purchase = 1 AND has_cart = 0)
        AS purchase_without_cart_sessions

FROM session_summary;