-- Zomato Analytics
-- Migration 06: Preserve source record lineage

BEGIN;

ALTER TABLE analytics.orders
ADD COLUMN source_record_number BIGINT;

ALTER TABLE analytics.orders
ADD CONSTRAINT uq_orders_source_record_number
UNIQUE (source_record_number);

COMMIT;
