# Zomato Food Dataset Validation

## 1. Objective

Validate the structure, candidate key, missing values,
duplicate names, and category consistency of food.csv.

## 2. Dataset Overview

- Total records: 371,561
- Columns:
  - Unnamed: 0
  - f_id
  - item
  - veg_or_non_veg

## 3. Candidate Primary Key Validation

The f_id column has:

- Missing values: 0
- Unique values: 371,561
- Duplicate values: 0

Conclusion: f_id is a strong candidate primary key.
A database constraint has not yet been implemented.

## 4. Source Index Investigation

The Unnamed: 0 column has:

- Missing values: 0
- Unique values: 371,561
- Duplicate values: 0
- Minimum: 0
- Maximum: 371,560
- Exact match with the zero-based row sequence

Conclusion: This column is consistent with an exported row index,
not a verified business identifier.

## 5. Item Name Validation

- Missing item names: 1
- Unique item names: 369,355
- Duplicate item-name rows: 2,205

Duplicate names do not necessarily indicate duplicate food records.
The f_id values are unique.

## 6. Food Category Distribution

- Veg: 270,776
- Non-veg: 100,784
- Missing: 1

The missing category is retained as a data-quality exception.
No category has been inferred or imputed.

## 7. Exact Duplicate Records

- Exact duplicate rows: 0

## 8. Relationship Limitations

- orders.csv does not contain f_id.
- food.csv does not contain r_id.
- A direct food-to-orders relationship cannot be established
  from the available columns.
- A restaurant master dataset has not been identified.

## 9. Conclusion

f_id is a candidate primary key for the food dataset.
The dataset contains one missing item and one missing category.
Duplicate item names exist, but they are not sufficient evidence
for deleting records.

Food-to-orders and food-to-restaurant relationships remain
unverified. No unsupported joins should be performed.
