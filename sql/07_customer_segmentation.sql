CREATE TABLE customer_summary AS
SELECT
    user_id,

    MIN(session_start) AS first_activity,
    MAX(session_end) AS last_activity,

    COUNT(*) AS total_sessions,

    SUM(view_count) AS total_views,
    SUM(cart_count) AS total_cart_events,
    SUM(purchase_count) AS total_purchases,

    SUM(has_purchase) AS purchasing_sessions,

    SUM(session_revenue) AS total_revenue

FROM session_summary
GROUP BY user_id;

WITH customer_segments AS (
    SELECT
        *,
        CASE
            WHEN purchasing_sessions >= 2
                THEN 'Repeat Buyer'

            WHEN purchasing_sessions = 1
                THEN 'Single-session Buyer'

            WHEN total_cart_events > 0
                THEN 'Cart Abandoner'

            WHEN total_sessions >= 2
                THEN 'Returning Browser'

            ELSE 'Single-session Browser'

        END AS customer_segment

    FROM customer_summary
)

SELECT
    customer_segment,

    COUNT(*) AS total_users,

    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (), 2
    ) AS user_percentage,

    ROUND(SUM(total_revenue), 2)
        AS segment_revenue,

    ROUND(AVG(total_revenue), 2)
        AS revenue_per_user,

    ROUND(AVG(total_sessions), 2)
        AS avg_sessions

FROM customer_segments
GROUP BY customer_segment
ORDER BY total_users DESC;