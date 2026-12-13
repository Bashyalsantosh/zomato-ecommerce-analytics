-- Zomato Analytics
-- Migration 01: Create database schemas

BEGIN;

CREATE SCHEMA IF NOT EXISTS staging;
CREATE SCHEMA IF NOT EXISTS analytics;
CREATE SCHEMA IF NOT EXISTS audit;

COMMENT ON SCHEMA staging IS
'Source data staging layer';

COMMENT ON SCHEMA analytics IS
'Curated analytical data layer';

COMMENT ON SCHEMA audit IS
'Data quality and validation layer';

COMMIT;
