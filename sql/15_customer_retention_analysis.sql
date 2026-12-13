-- Zomato Customer Behavior Analytics
-- Module 15: Monthly and Cohort Retention Analysis
--
-- Data source: analytics.orders
-- Grain: distinct customer activity per calendar month
-- These are activity-based metrics, not confirmed purchase retention.

-- ============================================================
-- 1. MONTHLY CUSTOMER RETENTION
-- ============================================================

WITH monthly_activity AS (
    SELECT DISTINCT
        DATE_TRUNC('month', order_date)::DATE AS activity_month,
        user_id
    FROM analytics.orders
),
customer_first_activity AS (
    SELECT user_id, MIN(activity_month) AS first_activity_month
    FROM monthly_activity
    GROUP BY user_id
),
monthly_counts AS (
    SELECT activity_month, COUNT(*) AS active_customers
    FROM monthly_activity
    GROUP BY activity_month
),
monthly_new_returning AS (
    SELECT
        ma.activity_month,
        COUNT(*) FILTER (
            WHERE cfa.first_activity_month = ma.activity_month
        ) AS new_customers,
        COUNT(*) FILTER (
            WHERE cfa.first_activity_month < ma.activity_month
        ) AS returning_customers
    FROM monthly_activity ma
    JOIN customer_first_activity cfa ON cfa.user_id = ma.user_id
    GROUP BY ma.activity_month
),
monthly_retained AS (
    SELECT
        curr.activity_month,
        COUNT(*) AS retained_customers
    FROM monthly_activity curr
    JOIN monthly_activity prev
      ON prev.user_id = curr.user_id
     AND prev.activity_month =
         (curr.activity_month - INTERVAL '1 month')::DATE
    GROUP BY curr.activity_month
)
SELECT
    mc.activity_month,
    mc.active_customers,
    mnr.new_customers,
    mnr.returning_customers,
    prev.active_customers AS previous_month_active,
    COALESCE(mr.retained_customers, 0) AS retained_from_previous_month,
    ROUND(
        COALESCE(mr.retained_customers, 0) * 100.0 /
        NULLIF(prev.active_customers, 0), 2
    ) AS monthly_retention_percentage
FROM monthly_counts mc
JOIN monthly_new_returning mnr
  ON mnr.activity_month = mc.activity_month
LEFT JOIN monthly_counts prev
  ON prev.activity_month =
     (mc.activity_month - INTERVAL '1 month')::DATE
LEFT JOIN monthly_retained mr
  ON mr.activity_month = mc.activity_month
ORDER BY mc.activity_month;


-- ============================================================
-- 2. CUSTOMER COHORT RETENTION
-- ============================================================

WITH monthly_activity AS (
    SELECT DISTINCT
        DATE_TRUNC('month', order_date)::DATE AS activity_month,
        user_id
    FROM analytics.orders
),
customer_cohorts AS (
    SELECT user_id, MIN(activity_month) AS cohort_month
    FROM monthly_activity
    GROUP BY user_id
),
cohort_activity AS (
    SELECT
        cc.cohort_month,
        ma.activity_month,
        (
            EXTRACT(YEAR FROM ma.activity_month) * 12
            + EXTRACT(MONTH FROM ma.activity_month)
        ) -
        (
            EXTRACT(YEAR FROM cc.cohort_month) * 12
            + EXTRACT(MONTH FROM cc.cohort_month)
        ) AS cohort_age_month,
        COUNT(*) AS active_customers
    FROM customer_cohorts cc
    JOIN monthly_activity ma ON ma.user_id = cc.user_id
    GROUP BY cc.cohort_month, ma.activity_month
),
cohort_sizes AS (
    SELECT cohort_month, COUNT(*) AS cohort_size
    FROM customer_cohorts
    GROUP BY cohort_month
)
SELECT
    ca.cohort_month,
    ca.cohort_age_month,
    cs.cohort_size,
    ca.active_customers,
    ROUND(
        ca.active_customers * 100.0 / NULLIF(cs.cohort_size, 0), 2
    ) AS cohort_retention_percentage
FROM cohort_activity ca
JOIN cohort_sizes cs ON cs.cohort_month = ca.cohort_month
ORDER BY ca.cohort_month, ca.cohort_age_month;
