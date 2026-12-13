-- Zomato Analytics
-- Module 13: Customer Activity Analytics
--
-- Important data limitation:
-- The business grain of orders_raw is unconfirmed.
-- Therefore, source records are described as activity records,
-- not verified unique orders.

-- Query 1: Customer activity by age group

WITH customer_activity AS (
    SELECT
        c.user_id,
        c.age,
        COUNT(o.source_record_number) AS activity_records
    FROM analytics.customers c
    LEFT JOIN analytics.orders o
        ON c.user_id = o.user_id
    GROUP BY c.user_id, c.age
),
segmented_activity AS (
    SELECT
        CASE
            WHEN age BETWEEN 18 AND 21 THEN '18-21'
            WHEN age BETWEEN 22 AND 25 THEN '22-25'
            WHEN age BETWEEN 26 AND 29 THEN '26-29'
            WHEN age BETWEEN 30 AND 33 THEN '30-33'
        END AS age_group,
        activity_records
    FROM customer_activity
)
SELECT
    age_group,
    COUNT(*) AS total_customers,
    COUNT(*) FILTER (
        WHERE activity_records > 0
    ) AS customers_with_activity,
    ROUND(
        COUNT(*) FILTER (
            WHERE activity_records > 0
        ) * 100.0 / COUNT(*),
        2
    ) AS customer_activity_percentage,
    SUM(activity_records) AS total_activity_records,
    ROUND(
        AVG(activity_records) FILTER (
            WHERE activity_records > 0
        ), 2
    ) AS avg_records_per_active_customer
FROM segmented_activity
GROUP BY age_group
ORDER BY
    CASE age_group
        WHEN '18-21' THEN 1
        WHEN '22-25' THEN 2
        WHEN '26-29' THEN 3
        WHEN '30-33' THEN 4
    END;


-- Query 2: Age group and currency-wise recorded sales amount

SELECT
    CASE
        WHEN c.age BETWEEN 18 AND 21 THEN '18-21'
        WHEN c.age BETWEEN 22 AND 25 THEN '22-25'
        WHEN c.age BETWEEN 26 AND 29 THEN '26-29'
        WHEN c.age BETWEEN 30 AND 33 THEN '30-33'
    END AS age_group,
    o.currency,
    COUNT(*) AS activity_records,
    COUNT(DISTINCT o.user_id) AS active_customers,
    ROUND(SUM(o.sales_amount), 2) AS total_sales_amount
FROM analytics.customers c
JOIN analytics.orders o
    ON c.user_id = o.user_id
GROUP BY
    CASE
        WHEN c.age BETWEEN 18 AND 21 THEN '18-21'
        WHEN c.age BETWEEN 22 AND 25 THEN '22-25'
        WHEN c.age BETWEEN 26 AND 29 THEN '26-29'
        WHEN c.age BETWEEN 30 AND 33 THEN '30-33'
    END,
    o.currency
ORDER BY
    age_group,
    o.currency;
