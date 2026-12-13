-- Zomato Analytics
-- Module 14: Monthly Sales Trend and MoM Analysis
-- Note: Source business order grain is not confirmed.
-- Amounts are recorded sales amounts, not verified revenue.
-- INR and USD are analyzed separately.

-- 1. Monthly activity and recorded amount by currency
SELECT
    DATE_TRUNC('month', order_date)::DATE AS sales_month,
    currency,
    COUNT(*) AS activity_records,
    COUNT(DISTINCT user_id) AS active_customers,
    ROUND(SUM(sales_amount), 2) AS total_sales_amount,
    COUNT(*) FILTER (
        WHERE sales_amount = 0
    ) AS zero_amount_records,
    COUNT(*) FILTER (
        WHERE sales_amount < 0
    ) AS negative_amount_records
FROM analytics.orders
GROUP BY
    DATE_TRUNC('month', order_date),
    currency
ORDER BY
    sales_month,
    currency;

-- 2. INR monthly trend and month-over-month change
WITH monthly_sales AS (
    SELECT
        DATE_TRUNC('month', order_date)::DATE AS sales_month,
        COUNT(*) AS activity_records,
        COUNT(DISTINCT user_id) AS active_customers,
        SUM(sales_amount) AS total_sales_amount
    FROM analytics.orders
    WHERE currency = 'INR'
    GROUP BY DATE_TRUNC('month', order_date)
),
monthly_comparison AS (
    SELECT
        sales_month,
        activity_records,
        active_customers,
        total_sales_amount,
        LAG(total_sales_amount) OVER (
            ORDER BY sales_month
        ) AS previous_month_amount
    FROM monthly_sales
)
SELECT
    sales_month,
    activity_records,
    active_customers,
    ROUND(total_sales_amount, 2) AS total_sales_amount,
    ROUND(previous_month_amount, 2) AS previous_month_amount,
    ROUND(
        (total_sales_amount - previous_month_amount)
        * 100.0 / NULLIF(previous_month_amount, 0),
        2
    ) AS mom_change_percentage
FROM monthly_comparison
ORDER BY sales_month;

-- 3. Currency-level reconciliation
SELECT
    currency,
    COUNT(*) AS total_activity_records,
    COUNT(DISTINCT DATE_TRUNC('month', order_date)) AS months_present,
    ROUND(SUM(sales_amount), 2) AS total_recorded_amount,
    COUNT(*) FILTER (
        WHERE sales_amount = 0
    ) AS zero_amount_records,
    COUNT(*) FILTER (
        WHERE sales_amount < 0
    ) AS negative_amount_records
FROM analytics.orders
GROUP BY currency
ORDER BY currency;
