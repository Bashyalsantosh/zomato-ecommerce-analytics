-- Zomato Analytics
-- Module 11: Customer Demographic and Profile Analytics
-- Dataset: analytics.customers
-- Total source customer records: 100,000

-- 1. Occupation distribution
SELECT
    occupation,
    COUNT(*) AS customer_count,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
        2
    ) AS percentage
FROM analytics.customers
GROUP BY occupation
ORDER BY customer_count DESC;


-- 2. Monthly income distribution
SELECT
    monthly_income,
    COUNT(*) AS customer_count,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
        2
    ) AS percentage
FROM analytics.customers
GROUP BY monthly_income
ORDER BY customer_count DESC;


-- 3. Gender distribution
SELECT
    gender,
    COUNT(*) AS customer_count,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
        2
    ) AS percentage
FROM analytics.customers
GROUP BY gender
ORDER BY customer_count DESC;


-- 4. Marital status distribution
SELECT
    marital_status,
    COUNT(*) AS customer_count,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
        2
    ) AS percentage
FROM analytics.customers
GROUP BY marital_status
ORDER BY customer_count DESC;


-- 5. Educational qualification distribution
SELECT
    educational_qualifications,
    COUNT(*) AS customer_count,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
        2
    ) AS percentage
FROM analytics.customers
GROUP BY educational_qualifications
ORDER BY customer_count DESC;


-- 6. Family size distribution
SELECT
    family_size,
    COUNT(*) AS customer_count,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
        2
    ) AS percentage
FROM analytics.customers
GROUP BY family_size
ORDER BY family_size;
