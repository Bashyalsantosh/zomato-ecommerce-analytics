-- Zomato Analytics
-- Migration 07: Load curated order-related records
-- Business order grain remains unconfirmed.
-- source_record_number is an ingestion reference, not an order ID.

BEGIN;

INSERT INTO analytics.orders (
    source_record_number,
    order_date,
    sales_qty,
    sales_amount,
    currency,
    user_id,
    r_id
)
SELECT
    source_record_number,
    NULLIF(BTRIM(order_date), '')::DATE,
    NULLIF(BTRIM(sales_qty), '')::BIGINT,
    NULLIF(BTRIM(sales_amount), '')::NUMERIC,
    UPPER(
        REGEXP_REPLACE(
            currency,
            '^[[:space:]]+|[[:space:]]+$',
            '',
            'g'
        )
    ),
    NULLIF(BTRIM(user_id), '')::BIGINT,
    CASE
        WHEN NULLIF(BTRIM(r_id), '') IS NULL THEN NULL
        ELSE REGEXP_REPLACE(BTRIM(r_id), '\.0$', '')
    END
FROM staging.orders_raw;

COMMIT;
