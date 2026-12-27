CREATE TABLE product_session_summary AS
SELECT
    user_id,
    user_session,
    product_id,

    MIN(CASE
        WHEN event_type = 'view'
        THEN event_time
    END) AS first_view,

    MIN(CASE
        WHEN event_type = 'cart'
        THEN event_time
    END) AS first_cart,

    MAX(CASE
        WHEN event_type = 'purchase'
        THEN event_time
    END) AS last_purchase

FROM events
WHERE user_session IS NOT NULL
    AND user_id IS NOT NULL
    AND product_id IS NOT NULL
GROUP BY user_id, user_session, product_id;

WITH funnel AS (
    SELECT
        user_id,
        user_session,

        MAX(first_view IS NOT NULL) AS viewed,

        MAX(CASE
            WHEN first_view IS NOT NULL
                AND first_cart >= first_view
            THEN 1 ELSE 0
        END) AS added_to_cart,

        MAX(CASE
            WHEN first_view IS NOT NULL
                AND first_cart >= first_view
                AND last_purchase >= first_cart
            THEN 1 ELSE 0
        END) AS purchased

    FROM product_session_summary
    GROUP BY user_id, user_session
)

SELECT
    SUM(viewed) AS view_sessions,
    SUM(added_to_cart) AS cart_sessions,
    SUM(purchased) AS purchase_sessions,

    ROUND(
        100.0 * SUM(added_to_cart)
        / NULLIF(SUM(viewed), 0), 2
    ) AS view_to_cart_rate,

    ROUND(
        100.0 * SUM(purchased)
        / NULLIF(SUM(added_to_cart), 0), 2
    ) AS cart_to_purchase_rate,

    ROUND(
        100.0 * SUM(purchased)
        / NULLIF(SUM(viewed), 0), 2
    ) AS overall_conversion_rate

FROM funnel;