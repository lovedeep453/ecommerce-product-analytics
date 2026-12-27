CREATE TABLE daily_user_activity AS
SELECT DISTINCT
    user_id,
    DATE(event_time) AS activity_date
FROM events
WHERE user_id IS NOT NULL
    AND event_time IS NOT NULL;

CREATE TABLE user_cohorts AS
SELECT
    user_id,
    MIN(activity_date) AS cohort_date
FROM daily_user_activity
GROUP BY user_id;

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