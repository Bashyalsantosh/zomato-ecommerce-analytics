# Zomato Analytics — Schema Inventory

Educational dataset; not verified official Zomato data.
Raw files are read-only.

## users.csv

- Rows: 100,000
- Columns: 12
- Exact duplicate rows: 0

| Column | Type | Missing | Unique | Candidate key |
|---|---|---:|---:|---|
| `Unnamed: 0` | `int64` | 0 | 100,000 | No |
| `user_id` | `int64` | 0 | 100,000 | Yes |
| `name` | `str` | 0 | 71,251 | No |
| `email` | `str` | 0 | 85,662 | No |
| `password` | `str` | 0 | 100,000 | No |
| `Age` | `int64` | 0 | 16 | No |
| `Gender` | `str` | 0 | 2 | No |
| `Marital Status` | `str` | 0 | 3 | No |
| `Occupation` | `str` | 0 | 4 | No |
| `Monthly Income` | `str` | 0 | 5 | No |
| `Educational Qualifications` | `str` | 0 | 5 | No |
| `Family size` | `int64` | 0 | 6 | No |

**Candidate keys:** user_id

## orders.csv

- Rows: 150,281
- Columns: 7
- Exact duplicate rows: 0

| Column | Type | Missing | Unique | Candidate key |
|---|---|---:|---:|---|
| `Unnamed: 0` | `int64` | 0 | 150,281 | No |
| `order_date` | `str` | 0 | 806 | No |
| `sales_qty` | `int64` | 0 | 566 | No |
| `sales_amount` | `int64` | 0 | 7,983 | No |
| `currency` | `str` | 0 | 3 | No |
| `user_id` | `int64` | 0 | 77,929 | No |
| `r_id` | `float64` | 1,617 | 148,541 | No |

**Candidate keys:** None

## food.csv

- Rows: 371,561
- Columns: 4
- Exact duplicate rows: 0

| Column | Type | Missing | Unique | Candidate key |
|---|---|---:|---:|---|
| `Unnamed: 0` | `int64` | 0 | 371,561 | No |
| `f_id` | `str` | 0 | 371,561 | Yes |
| `item` | `str` | 1 | 369,355 | No |
| `veg_or_non_veg` | `str` | 1 | 2 | No |

**Candidate keys:** f_id

## Relationships

- users.user_id -> orders.user_id: 150,281 references; 0 unmatched
- orders.f_id -> food.f_id: Not possible; orders has no f_id.
- food.r_id -> orders.r_id: Not possible; food has no r_id.
- orders.r_id -> restaurant master: No master dataset available.

## Limitations

- Candidate keys are not database constraints.
- Business order grain remains unconfirmed.
- Do not invent joins or deduplicate without evidence.
- Sensitive customer values are excluded.
