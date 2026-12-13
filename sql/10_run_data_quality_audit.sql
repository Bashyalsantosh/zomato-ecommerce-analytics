-- Zomato Analytics
-- Migration 10: Run repeatable data quality audit
-- Orders are source records; business order grain is unconfirmed.

BEGIN;

DO $$
DECLARE
    v_run_id BIGINT;
BEGIN
    -- Start a new audit execution
    INSERT INTO audit.audit_runs (status)
    VALUES ('RUNNING')
    RETURNING audit_run_id INTO v_run_id;

    -- Store individual data quality checks
    INSERT INTO audit.audit_results (
        audit_run_id,
        schema_name,
        table_name,
        check_name,
        records_checked,
        failed_records,
        status
    )
    VALUES

    -- 1. Customer IDs must not be NULL
    (
        v_run_id, 'analytics', 'customers',
        'customer_id_not_null',
        (SELECT COUNT(*) FROM analytics.customers),
        (SELECT COUNT(*) FROM analytics.customers
         WHERE user_id IS NULL),
        CASE WHEN (SELECT COUNT(*) FROM analytics.customers
                   WHERE user_id IS NULL) = 0
             THEN 'PASS' ELSE 'FAIL' END
    ),

    -- 2. Customer IDs must be unique
    (
        v_run_id, 'analytics', 'customers',
        'customer_id_unique',
        (SELECT COUNT(*) FROM analytics.customers),
        (SELECT COUNT(user_id) - COUNT(DISTINCT user_id)
         FROM analytics.customers),
        CASE WHEN (SELECT COUNT(user_id) - COUNT(DISTINCT user_id)
                   FROM analytics.customers) = 0
             THEN 'PASS' ELSE 'FAIL' END
    ),

    -- 3. Source record numbers must not be NULL
    (
        v_run_id, 'analytics', 'orders',
        'source_record_number_not_null',
        (SELECT COUNT(*) FROM analytics.orders),
        (SELECT COUNT(*) FROM analytics.orders
         WHERE source_record_number IS NULL),
        CASE WHEN (SELECT COUNT(*) FROM analytics.orders
                   WHERE source_record_number IS NULL) = 0
             THEN 'PASS' ELSE 'FAIL' END
    ),

    -- 4. Source record numbers must be unique
    (
        v_run_id, 'analytics', 'orders',
        'source_record_number_unique',
        (SELECT COUNT(*) FROM analytics.orders),
        (SELECT COUNT(source_record_number)
                - COUNT(DISTINCT source_record_number)
         FROM analytics.orders),
        CASE WHEN (SELECT COUNT(source_record_number)
                          - COUNT(DISTINCT source_record_number)
                   FROM analytics.orders) = 0
             THEN 'PASS' ELSE 'FAIL' END
    ),

    -- 5. Every order customer reference must exist
    (
        v_run_id, 'analytics', 'orders',
        'customer_reference_valid',
        (SELECT COUNT(*) FROM analytics.orders),
        (
            SELECT COUNT(*)
            FROM analytics.orders o
            LEFT JOIN analytics.customers c
                ON o.user_id = c.user_id
            WHERE c.user_id IS NULL
        ),
        CASE WHEN (
            SELECT COUNT(*)
            FROM analytics.orders o
            LEFT JOIN analytics.customers c
                ON o.user_id = c.user_id
            WHERE c.user_id IS NULL
        ) = 0 THEN 'PASS' ELSE 'FAIL' END
    ),

    -- 6. Order dates must not be NULL
    (
        v_run_id, 'analytics', 'orders',
        'order_date_not_null',
        (SELECT COUNT(*) FROM analytics.orders),
        (SELECT COUNT(*) FROM analytics.orders
         WHERE order_date IS NULL),
        CASE WHEN (SELECT COUNT(*) FROM analytics.orders
                   WHERE order_date IS NULL) = 0
             THEN 'PASS' ELSE 'FAIL' END
    ),

    -- 7. Food IDs must not be NULL
    (
        v_run_id, 'analytics', 'food',
        'food_id_not_null',
        (SELECT COUNT(*) FROM analytics.food),
        (SELECT COUNT(*) FROM analytics.food
         WHERE f_id IS NULL),
        CASE WHEN (SELECT COUNT(*) FROM analytics.food
                   WHERE f_id IS NULL) = 0
             THEN 'PASS' ELSE 'FAIL' END
    ),

    -- 8. Food IDs must be unique
    (
        v_run_id, 'analytics', 'food',
        'food_id_unique',
        (SELECT COUNT(*) FROM analytics.food),
        (SELECT COUNT(f_id) - COUNT(DISTINCT f_id)
         FROM analytics.food),
        CASE WHEN (SELECT COUNT(f_id) - COUNT(DISTINCT f_id)
                   FROM analytics.food) = 0
             THEN 'PASS' ELSE 'FAIL' END
    );

    -- Complete the audit execution
    UPDATE audit.audit_runs
    SET
        completed_at = CURRENT_TIMESTAMP,
        status = 'COMPLETED'
    WHERE audit_run_id = v_run_id;

END $$;

COMMIT;
