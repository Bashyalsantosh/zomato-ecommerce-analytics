# Zomato Analytics — Relational Data Modeling

## 1. Objective

Design a relational model based only on verified source dataset
columns and relationships.

## 2. Source Entities

### Users

- Source: users.csv
- Records: 100,000
- Candidate Primary Key: user_id
- Attributes: Age, Gender, Marital Status, Occupation,
  Monthly Income, Educational Qualifications, Family size

Sensitive fields such as name, email and password are excluded
from the analytical model.

### Orders

- Source: orders.csv
- Records: 150,281
- Available attributes: order_date, sales_qty, sales_amount,
  currency, user_id, r_id
- Verified business order_id: Not available
- Business record grain: Unconfirmed

### Food

- Source: food.csv
- Records: 371,561
- Candidate Primary Key: f_id
- Attributes: item, veg_or_non_veg

## 3. Verified Relationship

users.user_id -> orders.user_id

- 150,281 non-null order-side references
- 0 unmatched references
- Source-level relationship validated
- Database Foreign Key constraint not yet established

## 4. Unresolved Relationships

- orders.csv has no f_id; food-to-order relationship cannot be established.
- food.csv has no r_id; food-to-restaurant relationship cannot be established.
- No restaurant master dataset is available.
- No verified order_id exists.

## 5. Proposed Logical Model

USERS (1) -------- (M) ORDERS

FOOD remains an independent source entity until a valid
relationship key is discovered.

## 6. Modeling Rules

- user_id is the candidate key for Users.
- f_id is the candidate key for Food.
- Do not invent an order primary key.
- Do not assume each source row is one unique business order.
- Do not create unsupported foreign keys.
- Preserve source records and traceability.
- Exclude customer authentication and direct identifying fields.

## 7. Open Questions

1. What is the actual business grain of an orders row?
2. Does r_id map to a restaurant master dataset?
3. Is there an external food-to-restaurant mapping?
4. What do zero and negative sales amounts represent?

## 8. Next Phase

Review the logical model, then design a normalized analytical
database schema and SQL transformations.
