# Zomato Orders Data Grain Investigation

## 1. Objective

Investigate the grain of orders.csv and determine whether
each source row can be confirmed as one unique order.

## 2. Dataset Overview

- Total records: 150,281
- Available columns:
  - Unnamed: 0
  - order_date
  - sales_qty
  - sales_amount
  - currency
  - user_id
  - r_id

## 3. Source Index Investigation

The `Unnamed: 0` column has:

- 150,281 unique values
- Zero missing values
- Zero duplicate values
- Minimum: 0
- Maximum: 150,280
- Exact match with the zero-based row sequence

Conclusion: This column is consistent with an exported row index.
It is not verified as a business order identifier.

## 4. Customer-Date-Restaurant Investigation

The combination of:

- user_id
- order_date
- r_id

did not produce repeated combinations in the investigation.

However, r_id is missing in 1,617 records.
Therefore, uniqueness of this combination does not establish
a globally reliable order key.

## 5. Customer-Date Pair Investigation

- Repeated customer-date groups: 153
- Records in these groups: 306
- Each group contains two records.
- Groups with two distinct non-null restaurant IDs: 150
- Groups with one missing restaurant ID: 3
- Groups with different quantities: 101
- Groups with different sales amounts: 152
- Groups with different currencies: 0

These results show that customers can have multiple records
on the same date. They do not prove whether each record
represents a separate order.

## 6. Data Grain Conclusion

The exact business grain of the source dataset remains unconfirmed.

The available columns do not include a verified order_id.
The `Unnamed: 0` field behaves like a source row index.

For current analysis, each row will be treated as a source
transaction-related record, not as a confirmed unique order.

## 7. Limitations and Next Steps

- Obtain source documentation or a reliable data dictionary.
- Confirm the meaning and unit of sales_qty.
- Confirm whether sales_amount represents transaction value,
  aggregated sales, or another measure.
- Confirm whether one row represents an order, an order line,
  or an aggregated customer-restaurant-date record.
- Do not deduplicate records without business evidence.
- Do not interpret record count as unique order count.
