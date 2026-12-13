-- -- Zomato Analytics
-- Migration 02: Create raw staging tables
-- Source values are initially stored as TEXT.
-- source_record_number is an ingestion identifier,
-- not a business primary key.

BEGIN;

CREATE TABLE IF NOT EXISTS staging.users_raw (
    source_record_number BIGINT PRIMARY KEY,
    user_id TEXT,
    age TEXT,
    gender TEXT,
    marital_status TEXT,
    occupation TEXT,
    monthly_income TEXT,
    educational_qualifications TEXT,
    family_size TEXT
);

CREATE TABLE IF NOT EXISTS staging.orders_raw (
    source_record_number BIGINT PRIMARY KEY,
    order_date TEXT,
    sales_qty TEXT,
    sales_amount TEXT,
    currency TEXT,
    user_id TEXT,
    r_id TEXT
);

CREATE TABLE IF NOT EXISTS staging.food_raw (
    source_record_number BIGINT PRIMARY KEY,
    f_id TEXT,
    item TEXT,
    veg_or_non_veg TEXT
);

COMMENT ON TABLE staging.users_raw IS
'Customer source data excluding direct identifiers and authentication fields';

COMMENT ON TABLE staging.orders_raw IS
'Order-related source records; business grain remains unconfirmed';

COMMENT ON TABLE staging.food_raw IS
'Food source records without an assumed relationship to orders';

COMMIT;
