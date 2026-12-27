import mysql.connector
import pandas as pd
import os

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    database="ecommerce_analytics"
)

os.makedirs("data/exports", exist_ok=True)


def export_query(query, filename):

    cursor = connection.cursor()

    cursor.execute(query)

    rows = cursor.fetchall()

    columns = cursor.column_names

    df = pd.DataFrame(rows, columns=columns)

    output_path = f"data/exports/{filename}.csv"

    df.to_csv(output_path, index=False)

    cursor.close()

    print(f"Exported {filename}: {len(df)} rows")

overall_kpis_query = """
SELECT
    COUNT(*) AS total_users,

    SUM(total_sessions) AS total_sessions,

    SUM(total_views) AS total_views,

    SUM(total_cart_events) AS total_cart_events,

    SUM(total_purchases) AS total_purchases,

    SUM(total_revenue) AS total_revenue,

    SUM(purchasing_sessions > 0) AS paying_users,

    SUM(purchasing_sessions) AS purchasing_sessions,

    ROUND(
        100.0 * SUM(purchasing_sessions > 0)
        / COUNT(*), 2
    ) AS user_conversion_rate,

    ROUND(
        100.0 * SUM(purchasing_sessions)
        / SUM(total_sessions), 2
    ) AS session_conversion_rate,

    ROUND(
        SUM(total_revenue) / COUNT(*), 2
    ) AS revenue_per_user

FROM customer_summary;
"""

export_query(overall_kpis_query, "overall_kpis")

daily_kpis_query = """
SELECT
    DATE(event_time) AS activity_date,
    COUNT(DISTINCT user_id) AS daily_active_users,
    COUNT(DISTINCT user_id, user_session) AS total_sessions,

    SUM(event_type = 'view') AS total_views,
    SUM(event_type = 'cart') AS total_cart_events,
    SUM(event_type = 'purchase') AS total_purchases,

    COUNT(DISTINCT CASE
        WHEN event_type = 'purchase' THEN user_id
    END) AS paying_users,

    SUM(CASE
        WHEN event_type = 'purchase' THEN price
        ELSE 0
    END) AS total_revenue,

    ROUND(
        100.0 * COUNT(DISTINCT
            CASE WHEN event_type = 'purchase' THEN user_id END,
            CASE WHEN event_type = 'purchase' THEN user_session END
        ) / NULLIF(COUNT(DISTINCT user_id, user_session), 0),
        2
    ) AS session_conversion_rate

FROM events
GROUP BY DATE(event_time)
ORDER BY activity_date;
"""

export_query(daily_kpis_query, "daily_kpis")

funnel_query = """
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
    'Product View' AS stage,
    SUM(viewed) AS sessions,
    1 AS stage_order
FROM funnel

UNION ALL

SELECT
    'Add to Cart',
    SUM(added_to_cart),
    2
FROM funnel

UNION ALL

SELECT
    'Purchase',
    SUM(purchased),
    3
FROM funnel;
"""

export_query(funnel_query, "conversion_funnel")

segments_query = """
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
"""

export_query(segments_query, "customer_segments")

retention_query = """
WITH cohort_sizes AS (
    SELECT
        cohort_date,
        COUNT(*) AS cohort_size
    FROM user_cohorts
    GROUP BY cohort_date
),

retention AS (
    SELECT
        c.cohort_date,

        DATEDIFF(
            a.activity_date,
            c.cohort_date
        ) AS day_number,

        COUNT(DISTINCT a.user_id)
            AS retained_users

    FROM user_cohorts c
    JOIN daily_user_activity a
        ON c.user_id = a.user_id

    GROUP BY
        c.cohort_date,
        day_number
)

SELECT
    r.cohort_date,
    s.cohort_size,
    r.day_number,
    r.retained_users,

    ROUND(
        100.0 * r.retained_users /
        s.cohort_size, 2
    ) AS retention_rate

FROM retention r
JOIN cohort_sizes s
    ON r.cohort_date = s.cohort_date

WHERE r.day_number IN (0, 1, 3, 7, 14)

ORDER BY
    r.cohort_date,
    r.day_number;
"""

export_query(retention_query, "retention_cohorts")

connection.close()

print("\nAll datasets exported successfully!")