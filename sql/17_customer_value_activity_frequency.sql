-- ============================================================
-- Module 17: Customer Value & Activity Frequency Analysis
-- Project: Zomato E-commerce Customer Behavior Analytics
--
-- Important definitions:
-- 1. One row in analytics.orders = one activity record.
-- 2. Activity records are NOT confirmed unique orders.
-- 3. Customer value = observed recorded sales amount.
-- 4. Customer value is calculated separately by currency.
-- 5. This is NOT predictive Customer Lifetime Value (CLV).
-- 6. source_record_number is an ingestion reference, not an order ID.
-- 7. Recorded sales amount is not verified revenue.
-- 8. USD has only two customers; avoid statistical comparison
--    with the INR customer population.
-- ============================================================


-- 1. Customer-level value and activity summary
-- Grain: one row per user_id and currency.
-- customer_count represents customer-currency combinations.
-- Customers appearing in multiple currencies are counted separately.

WITH customer_value AS (
    SELECT
        user_id,
        currency,
        COUNT(*) AS activity_record_count,
        SUM(sales_qty) AS total_recorded_sales_quantity,
        SUM(sales_amount) AS observed_customer_value,
        AVG(sales_amount) AS average_recorded_amount_per_activity,
        COUNT(*) FILTER (
            WHERE sales_amount = 0
        ) AS zero_amount_records,
        COUNT(*) FILTER (
            WHERE sales_amount < 0
        ) AS negative_amount_records,
        COUNT(*) FILTER (
            WHERE sales_amount > 0
        ) AS positive_amount_records
    FROM analytics.orders
    GROUP BY user_id, currency
)
SELECT
    currency,
    COUNT(*) AS customer_count,
    SUM(activity_record_count) AS total_activity_records,
    SUM(total_recorded_sales_quantity) AS total_recorded_quantity,
    SUM(observed_customer_value) AS total_recorded_sales_amount,
    SUM(positive_amount_records) AS positive_amount_records,
    SUM(zero_amount_records) AS zero_amount_records,
    SUM(negative_amount_records) AS negative_amount_records,
    ROUND(AVG(observed_customer_value), 2)
        AS average_observed_customer_value,
    ROUND(AVG(activity_record_count), 2)
        AS average_activity_records_per_customer,
    MIN(observed_customer_value) AS minimum_customer_value,
    MAX(observed_customer_value) AS maximum_customer_value
FROM customer_value
GROUP BY currency
ORDER BY currency;


-- 2. Customer activity frequency distribution
-- Grain: one row per customer-currency combination.

WITH customer_activity AS (
    SELECT
        user_id,
        currency,
        COUNT(*) AS activity_record_count
    FROM analytics.orders
    GROUP BY user_id, currency
)
SELECT
    currency,
    activity_record_count,
    COUNT(*) AS customer_count,
    ROUND(
        COUNT(*) * 100.0 /
        SUM(COUNT(*)) OVER (PARTITION BY currency),
        2
    ) AS customer_percentage
FROM customer_activity
GROUP BY currency, activity_record_count
ORDER BY currency, activity_record_count;


-- 3. Top 20 customer ranks by observed value
-- Ranking is separated by currency.
-- DENSE_RANK keeps customers with equal values at the same rank.
-- The result may contain more than 20 customers when ties occur.

WITH customer_value AS (
    SELECT
        user_id,
        currency,
        COUNT(*) AS activity_record_count,
        SUM(sales_qty) AS total_recorded_sales_quantity,
        SUM(sales_amount) AS observed_customer_value,
        AVG(sales_amount) AS average_recorded_amount_per_activity
    FROM analytics.orders
    GROUP BY user_id, currency
),
ranked_customers AS (
    SELECT
        *,
        DENSE_RANK() OVER (
            PARTITION BY currency
            ORDER BY observed_customer_value DESC
        ) AS value_rank
    FROM customer_value
)
SELECT
    currency,
    value_rank,
    user_id,
    activity_record_count,
    total_recorded_sales_quantity,
    observed_customer_value,
    ROUND(average_recorded_amount_per_activity, 2)
        AS average_recorded_amount_per_activity
FROM ranked_customers
WHERE value_rank <= 20
ORDER BY currency, value_rank, user_id;


-- 4. INR observed customer value distribution
-- Descriptive percentiles, not predictive CLV.
-- USD is excluded because it contains only two customers.

WITH customer_value AS (
    SELECT
        user_id,
        SUM(sales_amount) AS observed_customer_value
    FROM analytics.orders
    WHERE currency = 'INR'
    GROUP BY user_id
)
SELECT
    COUNT(*) AS customer_count,
    ROUND(AVG(observed_customer_value), 2) AS average_value,
    ROUND(
        PERCENTILE_CONT(0.50) WITHIN GROUP (
            ORDER BY observed_customer_value
        )::numeric, 2
    ) AS median_value,
    ROUND(
        PERCENTILE_CONT(0.75) WITHIN GROUP (
            ORDER BY observed_customer_value
        )::numeric, 2
    ) AS p75_value,
    ROUND(
        PERCENTILE_CONT(0.90) WITHIN GROUP (
            ORDER BY observed_customer_value
        )::numeric, 2
    ) AS p90_value,
    ROUND(
        PERCENTILE_CONT(0.95) WITHIN GROUP (
            ORDER BY observed_customer_value
        )::numeric, 2
    ) AS p95_value
FROM customer_value;


-- 5. INR activity frequency distribution percentiles
-- USD is excluded because it contains only two customers.

WITH customer_frequency AS (
    SELECT
        user_id,
        COUNT(*) AS activity_record_count
    FROM analytics.orders
    WHERE currency = 'INR'
    GROUP BY user_id
)
SELECT
    COUNT(*) AS customer_count,
    ROUND(AVG(activity_record_count), 2) AS average_frequency,
    PERCENTILE_CONT(0.50) WITHIN GROUP (
        ORDER BY activity_record_count
    ) AS median_frequency,
    PERCENTILE_CONT(0.75) WITHIN GROUP (
        ORDER BY activity_record_count
    ) AS p75_frequency,
    PERCENTILE_CONT(0.90) WITHIN GROUP (
        ORDER BY activity_record_count
    ) AS p90_frequency
FROM customer_frequency;


-- 6. INR customer value segmentation
-- CUME_DIST keeps customers with equal values together.
-- Segment sizes may differ from exactly 20% because ties
-- are not split across segments.
-- These are relative percentile-based groups, not externally
-- defined business value categories.

WITH customer_value AS (
    SELECT
        user_id,
        SUM(sales_amount) AS observed_customer_value
    FROM analytics.orders
    WHERE currency = 'INR'
    GROUP BY user_id
),
ranked_customers AS (
    SELECT
        user_id,
        observed_customer_value,
        CUME_DIST() OVER (
            ORDER BY observed_customer_value DESC
        ) AS cumulative_distribution
    FROM customer_value
),
segmented_customers AS (
    SELECT
        user_id,
        observed_customer_value,
        CASE
            WHEN cumulative_distribution <= 0.20 THEN 1
            WHEN cumulative_distribution <= 0.40 THEN 2
            WHEN cumulative_distribution <= 0.60 THEN 3
            WHEN cumulative_distribution <= 0.80 THEN 4
            ELSE 5
        END AS value_segment
    FROM ranked_customers
)
SELECT
    CASE value_segment
        WHEN 1 THEN 'Top 20%'
        WHEN 2 THEN 'Second 20%'
        WHEN 3 THEN 'Middle 20%'
        WHEN 4 THEN 'Fourth 20%'
        WHEN 5 THEN 'Bottom 20%'
    END AS customer_value_segment,
    COUNT(*) AS customer_count,
    MIN(observed_customer_value) AS minimum_value,
    MAX(observed_customer_value) AS maximum_value,
    ROUND(AVG(observed_customer_value), 2)
        AS average_customer_value
FROM segmented_customers
GROUP BY value_segment
ORDER BY value_segment;


-- 7. Customer-level zero, negative and positive value distribution

WITH customer_value AS (
    SELECT
        user_id,
        currency,
        SUM(sales_amount) AS observed_customer_value
    FROM analytics.orders
    GROUP BY user_id, currency
)
SELECT
    currency,
    CASE
        WHEN observed_customer_value > 0 THEN 'Positive Value'
        WHEN observed_customer_value = 0 THEN 'Zero Value'
        WHEN observed_customer_value < 0 THEN 'Negative Value'
    END AS customer_value_status,
    COUNT(*) AS customer_count
FROM customer_value
GROUP BY currency, customer_value_status
ORDER BY currency, customer_value_status;


-- 8. Activity frequency summary by currency

WITH customer_activity AS (
    SELECT
        user_id,
        currency,
        COUNT(*) AS activity_record_count
    FROM analytics.orders
    GROUP BY user_id, currency
)
SELECT
    currency,
    COUNT(*) AS customer_count,
    MIN(activity_record_count) AS minimum_activity_records,
    MAX(activity_record_count) AS maximum_activity_records,
    ROUND(AVG(activity_record_count), 2)
        AS average_activity_records,
    PERCENTILE_CONT(0.50) WITHIN GROUP (
        ORDER BY activity_record_count
    ) AS median_activity_records
FROM customer_activity
GROUP BY currency
ORDER BY currency;


-- ============================================================
-- End of Module 17
-- ============================================================
