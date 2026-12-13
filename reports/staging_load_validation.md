# PostgreSQL Staging Load Validation

## 1. Objective

Load the sanitized Zomato source datasets into PostgreSQL staging
tables and verify row counts, ingestion sequence, required identifiers,
and the customer reference relationship.

## 2. Database

- Database: `zomato_analytics`
- Schema: `staging`
- PostgreSQL: 16
- Loading method: PostgreSQL client-side `\copy`
- Transaction: Explicit `BEGIN` and `COMMIT`

## 3. Loaded Tables

| Staging table | Source dataset | Loaded rows | Columns |
|---|---|---:|---:|
| `staging.users_raw` | users.csv | 100,000 | 9 |
| `staging.orders_raw` | orders.csv | 150,281 | 7 |
| `staging.food_raw` | food.csv | 371,561 | 4 |
| **Total** | | **621,842** | |

## 4. Data Handling

- Source CSV files were not modified.
- The exported CSV index was excluded.
- `source_record_number` was generated as a sequential ingestion identifier.
- `name`, `email`, and `password` were excluded from customer staging data.
- Source values were initially loaded as TEXT.
- No unverified business primary key or foreign key was assumed.
- Order-related records are not claimed to represent confirmed unique orders.

## 5. Validation Results

### 5.1 Row Count and Ingestion Sequence

| Table | Total rows | Unique source numbers | First | Last |
|---|---:|---:|---:|---:|
| users_raw | 100,000 | 100,000 | 1 | 100,000 |
| orders_raw | 150,281 | 150,281 | 1 | 150,281 |
| food_raw | 371,561 | 371,561 | 1 | 371,561 |

Result: PASS

### 5.2 Required Identifier Validation

| Table | Missing or blank identifiers |
|---|---:|
| users_raw (`user_id`) | 0 |
| orders_raw (`user_id`) | 0 |
| food_raw (`f_id`) | 0 |

Result: PASS

### 5.3 Customer Reference Validation

| Metric | Result |
|---|---:|
| Total order-related records | 150,281 |
| Matched customer records | 150,281 |
| Unmatched customer records | 0 |

Join condition:

`TRIM(orders_raw.user_id) = TRIM(users_raw.user_id)`

Result: PASS

This confirms source-level customer reference matching.
It does not establish a database foreign key constraint.

## 6. Conclusion

All three sanitized datasets were loaded into PostgreSQL staging
tables. The loaded row counts, sequential ingestion identifiers,
required identifiers, and customer references passed the checks
performed in this validation.

The staging load is complete. Type conversion, business-rule
validation, and curated analytical modeling remain subsequent tasks.
