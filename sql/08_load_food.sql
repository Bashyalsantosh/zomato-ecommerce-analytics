-- Zomato Analytics
-- Migration 08: Load curated food data
-- Missing descriptive attributes are preserved as NULL.
-- No unsupported relationship to orders is assumed.

BEGIN;

INSERT INTO analytics.food (
    f_id,
    item,
    veg_or_non_veg
)
SELECT
    BTRIM(f_id),
    NULLIF(BTRIM(item), ''),
    NULLIF(BTRIM(veg_or_non_veg), '')
FROM staging.food_raw;

COMMIT;
