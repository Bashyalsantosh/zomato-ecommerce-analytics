-- Zomato Analytics
-- Migration 05: Load curated customer data
-- Direct identifiers and authentication fields are excluded.

BEGIN;

INSERT INTO analytics.customers (
    user_id,
    age,
    gender,
    marital_status,
    occupation,
    monthly_income,
    educational_qualifications,
    family_size
)
SELECT
    TRIM(user_id)::BIGINT,
    NULLIF(BTRIM(age), '')::SMALLINT,
    NULLIF(BTRIM(gender), ''),
    NULLIF(BTRIM(marital_status), ''),
    NULLIF(BTRIM(occupation), ''),
    NULLIF(BTRIM(monthly_income), ''),
    NULLIF(BTRIM(educational_qualifications), ''),
    NULLIF(BTRIM(family_size), '')::SMALLINT
FROM staging.users_raw;

COMMIT;
