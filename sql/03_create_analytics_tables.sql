-- Zomato Analytics
-- Migration 03: Create curated analytics tables
-- Source staging tables remain unchanged.

BEGIN;

CREATE TABLE IF NOT EXISTS analytics.customers (
    user_id BIGINT PRIMARY KEY,
    age SMALLINT,
    gender TEXT,
    marital_status TEXT,
    occupation TEXT,
    monthly_income TEXT,
    educational_qualifications TEXT,
    family_size SMALLINT
);

CREATE TABLE IF NOT EXISTS analytics.orders (
    order_date DATE,
    sales_qty BIGINT,
    sales_amount NUMERIC,
    currency TEXT,
    user_id BIGINT,
    r_id TEXT
);

CREATE TABLE IF NOT EXISTS analytics.food (
    f_id TEXT PRIMARY KEY,
    item TEXT,
    veg_or_non_veg TEXT
);

COMMENT ON TABLE analytics.customers IS
'Curated customer attributes; excludes direct personal identifiers';

COMMENT ON TABLE analytics.orders IS
'Curated order-related source records; business grain remains unconfirmed';

COMMENT ON TABLE analytics.food IS
'Curated food records; no unsupported relationship to orders is assumed';

COMMIT;
