-- Zomato Analytics
-- Module 12: Customer Demographic Segmentation
-- Age groups use equal four-year intervals.
-- These are analytical bands, not validated life-stage categories.

-- 1. Age group distribution
WITH customer_segments AS (
    SELECT
        user_id,
        CASE
            WHEN age BETWEEN 18 AND 21 THEN '18-21'
            WHEN age BETWEEN 22 AND 25 THEN '22-25'
            WHEN age BETWEEN 26 AND 29 THEN '26-29'
            WHEN age BETWEEN 30 AND 33 THEN '30-33'
        END AS age_group
    FROM analytics.customers
)
SELECT
    age_group,
    COUNT(*) AS customer_count,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
        2
    ) AS percentage
FROM customer_segments
GROUP BY age_group
ORDER BY MIN(
    CASE age_group
        WHEN '18-21' THEN 1
        WHEN '22-25' THEN 2
        WHEN '26-29' THEN 3
        WHEN '30-33' THEN 4
    END
);


-- 2. Occupation distribution within each age group
WITH customer_segments AS (
    SELECT
        CASE
            WHEN age BETWEEN 18 AND 21 THEN '18-21'
            WHEN age BETWEEN 22 AND 25 THEN '22-25'
            WHEN age BETWEEN 26 AND 29 THEN '26-29'
            WHEN age BETWEEN 30 AND 33 THEN '30-33'
        END AS age_group,
        occupation
    FROM analytics.customers
)
SELECT
    age_group,
    occupation,
    COUNT(*) AS customer_count,
    ROUND(
        COUNT(*) * 100.0
        / SUM(COUNT(*)) OVER (PARTITION BY age_group),
        2
    ) AS percentage_within_age_group
FROM customer_segments
GROUP BY age_group, occupation
ORDER BY
    CASE age_group
        WHEN '18-21' THEN 1
        WHEN '22-25' THEN 2
        WHEN '26-29' THEN 3
        WHEN '30-33' THEN 4
    END,
    customer_count DESC;


-- 3. Monthly income distribution within each age group
WITH customer_segments AS (
    SELECT
        CASE
            WHEN age BETWEEN 18 AND 21 THEN '18-21'
            WHEN age BETWEEN 22 AND 25 THEN '22-25'
            WHEN age BETWEEN 26 AND 29 THEN '26-29'
            WHEN age BETWEEN 30 AND 33 THEN '30-33'
        END AS age_group,
        monthly_income
    FROM analytics.customers
)
SELECT
    age_group,
    monthly_income,
    COUNT(*) AS customer_count,
    ROUND(
        COUNT(*) * 100.0
        / SUM(COUNT(*)) OVER (PARTITION BY age_group),
        2
    ) AS percentage_within_age_group
FROM customer_segments
GROUP BY age_group, monthly_income
ORDER BY
    CASE age_group
        WHEN '18-21' THEN 1
        WHEN '22-25' THEN 2
        WHEN '26-29' THEN 3
        WHEN '30-33' THEN 4
    END,
    customer_count DESC;
