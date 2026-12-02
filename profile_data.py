import pandas as pd

# ============================================================
# LOAD DATA
# ============================================================

customers = pd.read_csv("data/customers.csv")
products = pd.read_csv("data/products.csv")
orders = pd.read_csv("data/orders.csv")


# ============================================================
# 1. CUSTOMER PROFILING
# ============================================================

print("\n" + "=" * 60)
print("CUSTOMER DATA PROFILING")
print("=" * 60)

print("\nDataset Shape:")
print(customers.shape)

print("\nMissing Values:")
print(customers.isnull().sum())

print("\nDuplicate Rows:")
print(customers.duplicated().sum())

print("\nDuplicate Customer IDs:")
print(customers["customer_id"].duplicated().sum())

print("\nCity Distribution:")
print(customers["city"].value_counts())


# ============================================================
# 2. PRODUCT PROFILING
# ============================================================

print("\n" + "=" * 60)
print("PRODUCT DATA PROFILING")
print("=" * 60)

print("\nDataset Shape:")
print(products.shape)

print("\nMissing Values:")
print(products.isnull().sum())

print("\nDuplicate Rows:")
print(products.duplicated().sum())

print("\nDuplicate Product IDs:")
print(products["product_id"].duplicated().sum())

print("\nInvalid Prices:")
print((products["price"] <= 0).sum())

print("\nCategory Distribution:")
print(products["category"].value_counts(dropna=False))


# ============================================================
# 3. ORDER PROFILING
# ============================================================

print("\n" + "=" * 60)
print("ORDER DATA PROFILING")
print("=" * 60)

print("\nDataset Shape:")
print(orders.shape)

print("\nMissing Values:")
print(orders.isnull().sum())

print("\nDuplicate Rows:")
print(orders.duplicated().sum())

print("\nDuplicate Order IDs:")
print(orders["order_id"].duplicated().sum())

print("\nInvalid Quantities:")
print((orders["quantity"] <= 0).sum())


# ============================================================
# 4. REFERENTIAL INTEGRITY CHECKS
# ============================================================

print("\n" + "=" * 60)
print("REFERENTIAL INTEGRITY CHECKS")
print("=" * 60)

# Customers referenced in orders but not present in customers
invalid_customer_ids = orders[
    ~orders["customer_id"].isin(customers["customer_id"])
]

print("\nOrders with Invalid Customer IDs:")
print(len(invalid_customer_ids))


# Products referenced in orders but not present in products
invalid_product_ids = orders[
    ~orders["product_id"].isin(products["product_id"])
]

print("\nOrders with Invalid Product IDs:")
print(len(invalid_product_ids))