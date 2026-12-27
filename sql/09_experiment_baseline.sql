WITH user_funnel AS (
    SELECT
        user_id,

        MAX(first_view IS NOT NULL) AS viewed,

        MAX(
            CASE
                WHEN first_view IS NOT NULL
                AND first_cart >= first_view
                THEN 1 ELSE 0
            END
        ) AS added_to_cart

    FROM product_session_summary
    GROUP BY user_id
)

SELECT
    SUM(viewed) AS exposed_users,
    SUM(added_to_cart) AS converted_users,

    ROUND(
        100.0 * SUM(added_to_cart)
        / NULLIF(SUM(viewed), 0),
        4
    ) AS baseline_conversion_rate

FROM user_funnel;