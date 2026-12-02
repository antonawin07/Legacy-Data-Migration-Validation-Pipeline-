import pandas as pd
import os

 
# SETUP


# Create folders for rejected and cleaned data
os.makedirs("data/rejected", exist_ok=True)
os.makedirs("data/cleaned", exist_ok=True)



# 1. LOAD RAW DATA


customers = pd.read_csv("data/customers.csv")
products = pd.read_csv("data/products.csv")
orders = pd.read_csv("data/orders.csv")



# 2. CLEAN CUSTOMERS


print("\n" + "=" * 60)
print("CLEANING CUSTOMERS")
print("=" * 60)

# Remove completely duplicate rows
customers = customers.drop_duplicates().copy()

# Standardize city names
customers["city"] = (
    customers["city"]
    .str.strip()
    .str.title()
)

print("Customers after cleaning:", len(customers))

print("\nMissing values:")
print(customers.isnull().sum())

print("\nDuplicate customer IDs:")
print(customers["customer_id"].duplicated().sum())


# Save cleaned customers
customers.to_csv(
    "data/cleaned/customers_clean.csv",
    index=False
)


# ============================================================
# 3. CLEAN PRODUCTS
# ============================================================

print("\n" + "=" * 60)
print("CLEANING PRODUCTS")
print("=" * 60)

original_product_count = len(products)

# ------------------------------------------------------------
# Find products with invalid prices
# ------------------------------------------------------------

invalid_products = products[
    products["price"] <= 0
].copy()

invalid_products["rejection_reason"] = (
    "Invalid product price"
)

# Save rejected products
invalid_products.to_csv(
    "data/rejected/invalid_products.csv",
    index=False
)

# Keep only products with valid prices
products = products[
    products["price"] > 0
].copy()

# Handle missing categories
products["category"] = (
    products["category"]
    .fillna("Unknown")
)

print("Original products:", original_product_count)
print("Rejected products:", len(invalid_products))
print("Valid products:", len(products))

print("\nMissing values after cleaning:")
print(products.isnull().sum())

print("\nInvalid prices after cleaning:")
print((products["price"] <= 0).sum())


# Save cleaned products
products.to_csv(
    "data/cleaned/products_clean.csv",
    index=False
)


# ============================================================
# 4. CLEAN ORDERS
# ============================================================

print("\n" + "=" * 60)
print("CLEANING ORDERS")
print("=" * 60)

# ------------------------------------------------------------
# Remove exact duplicate orders
# ------------------------------------------------------------

orders = orders.drop_duplicates().copy()

orders_after_duplicates = len(orders)

print(
    "Orders after removing duplicates:",
    orders_after_duplicates
)


# ------------------------------------------------------------
# Create sets for fast validation
# ------------------------------------------------------------

customer_ids = set(
    customers["customer_id"]
)

product_ids = set(
    products["product_id"]
)


# ------------------------------------------------------------
# Create validation conditions
# ------------------------------------------------------------

# Quantity must be greater than zero
invalid_quantity = (
    orders["quantity"] <= 0
)

# Customer ID must exist
invalid_customer = ~orders[
    "customer_id"
].isin(customer_ids)

# Product ID must exist in CLEANED products
invalid_product = ~orders[
    "product_id"
].isin(product_ids)


# ------------------------------------------------------------
# Find orders with ANY problem
# ------------------------------------------------------------

invalid_order_mask = (
    invalid_quantity
    | invalid_customer
    | invalid_product
)


invalid_orders = orders[
    invalid_order_mask
].copy()


# ============================================================
# 5. CREATE REJECTION REASONS
# ============================================================

def get_rejection_reason(row):

    reasons = []

    if row["quantity"] <= 0:
        reasons.append("Invalid quantity")

    if row["customer_id"] not in customer_ids:
        reasons.append("Customer ID not found")

    if row["product_id"] not in product_ids:
        reasons.append("Product ID not found")

    return "; ".join(reasons)


invalid_orders["rejection_reason"] = (
    invalid_orders.apply(
        get_rejection_reason,
        axis=1
    )
)



# 6. SAVE REJECTED ORDERS


invalid_orders.to_csv(
    "data/rejected/invalid_orders.csv",
    index=False
)



# 7. KEEP ONLY VALID ORDERS


orders = orders[
    ~invalid_order_mask
].copy()



#  ORDER VALIDATION RESULTS
 

print("Rejected orders:", len(invalid_orders))
print("Valid orders:", len(orders))

print("\nRejection reasons:")
print(
    invalid_orders[
        "rejection_reason"
    ].value_counts()
)



# FINAL VALIDATION
 

print("\nValidation after cleaning:")

print(
    "Invalid quantities:",
    (orders["quantity"] <= 0).sum()
)

print(
    "Invalid customer IDs:",
    (~orders["customer_id"].isin(
        customer_ids
    )).sum()
)

print(
    "Invalid product IDs:",
    (~orders["product_id"].isin(
        product_ids
    )).sum()
)

#  RECORD COUNT CHECK


print("\n" + "=" * 60)
print("FINAL ORDER COUNT CHECK")
print("=" * 60)

print(
    "Valid orders:",
    len(orders)
)

print(
    "Rejected orders:",
    len(invalid_orders)
)

print(
    "Total after duplicate removal:",
    orders_after_duplicates
)

print(
    "Valid + Rejected:",
    len(orders) + len(invalid_orders)
)


if (
    len(orders) + len(invalid_orders)
    == orders_after_duplicates
):
    print(
        "\n✓ Order count validation PASSED"
    )
else:
    print(
        "\n✗ Order count validation FAILED"
    )



# SAVE CLEANED ORDERS


orders.to_csv(
    "data/cleaned/orders_clean.csv",
    index=False
)



#  FINAL SUMMARY


print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED")
print("=" * 60)

print("\nCleaned files created:")
print("✓ data/cleaned/customers_clean.csv")
print("✓ data/cleaned/products_clean.csv")
print("✓ data/cleaned/orders_clean.csv")

print("\nRejected files created:")
print("✓ data/rejected/invalid_products.csv")
print("✓ data/rejected/invalid_orders.csv")