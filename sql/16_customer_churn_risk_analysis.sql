-- Zomato Customer Behavior Analytics
-- Module 16: Customer Churn Risk & Inactivity Analysis
--
-- Data source: analytics.customers, analytics.orders
-- Snapshot date: Maximum observed order_date in analytics.orders
-- Classification: Based on days since last observed customer activity.
-- These are churn-risk proxies, not confirmed customer churn.

-- ============================================================
-- 1. CUSTOMER INACTIVITY SEGMENTATION
-- ============================================================

WITH snapshot AS (
    SELECT MAX(order_date) AS snapshot_date
    FROM analytics.orders
),
customer_last_activity AS (
    SELECT
        user_id,
        MAX(order_date) AS last_activity_date
    FROM analytics.orders
    GROUP BY user_id
),
customer_inactivity AS (
    SELECT
        c.user_id,
        cla.last_activity_date,
        s.snapshot_date,
        s.snapshot_date - cla.last_activity_date AS inactivity_days
    FROM analytics.customers c
    CROSS JOIN snapshot s
    LEFT JOIN customer_last_activity cla
        ON cla.user_id = c.user_id
),
segmented_customers AS (
    SELECT
        user_id,
        last_activity_date,
        inactivity_days,
        CASE
            WHEN last_activity_date IS NULL
                THEN 'No Observed Activity'
            WHEN inactivity_days <= 30
                THEN 'Active'
            WHEN inactivity_days <= 60
                THEN 'At Risk'
            WHEN inactivity_days <= 90
                THEN 'High Risk'
            ELSE 'Inactive'
        END AS customer_segment
    FROM customer_inactivity
)
SELECT
    customer_segment,
    COUNT(*) AS customer_count,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
        2
    ) AS customer_percentage
FROM segmented_customers
GROUP BY customer_segment
ORDER BY
    CASE customer_segment
        WHEN 'Active' THEN 1
        WHEN 'At Risk' THEN 2
        WHEN 'High Risk' THEN 3
        WHEN 'Inactive' THEN 4
        WHEN 'No Observed Activity' THEN 5
    END;
