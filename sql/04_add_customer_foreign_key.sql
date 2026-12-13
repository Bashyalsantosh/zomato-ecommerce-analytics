-- Zomato Analytics
-- Migration 04: Enforce customer reference in curated orders

BEGIN;

ALTER TABLE analytics.orders
ADD CONSTRAINT fk_orders_customer
FOREIGN KEY (user_id)
REFERENCES analytics.customers (user_id);

COMMIT;
