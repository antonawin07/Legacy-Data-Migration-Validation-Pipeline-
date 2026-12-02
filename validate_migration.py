import pandas as pd
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

# ============================================================
# 1. MYSQL CONNECTION
# ============================================================

connection = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST"),
    port=int(os.getenv("MYSQL_PORT")),
    user=os.getenv("MYSQL_USER"),
    password=os.getenv("MYSQL_PASSWORD"),
    database=os.getenv("MYSQL_DATABASE")
)

cursor = connection.cursor()

print("=" * 60)
print("MIGRATION VALIDATION")
print("=" * 60)


# ============================================================
# 2. LOAD CLEANED SOURCE DATA
# ============================================================

customers_source = pd.read_csv(
    "data/cleaned/customers_clean.csv"
)

products_source = pd.read_csv(
    "data/cleaned/products_clean.csv"
)

orders_source = pd.read_csv(
    "data/cleaned/orders_clean.csv"
)


# Expected source counts
expected_customers = len(customers_source)
expected_products = len(products_source)
expected_orders = len(orders_source)


print("\nSOURCE COUNTS")
print("-" * 40)

print("Customers:", expected_customers)
print("Products :", expected_products)
print("Orders   :", expected_orders)


# ============================================================
# 3. GET TARGET COUNTS FROM MYSQL
# ============================================================

cursor.execute(
    "SELECT COUNT(*) FROM customers"
)

target_customers = cursor.fetchone()[0]


cursor.execute(
    "SELECT COUNT(*) FROM products"
)

target_products = cursor.fetchone()[0]


cursor.execute(
    "SELECT COUNT(*) FROM orders"
)

target_orders = cursor.fetchone()[0]


print("\nTARGET COUNTS - MYSQL")
print("-" * 40)

print("Customers:", target_customers)
print("Products :", target_products)
print("Orders   :", target_orders)


# ============================================================
# 4. SOURCE-TARGET COUNT VALIDATION
# ============================================================

print("\n" + "=" * 60)
print("SOURCE-TARGET COUNT VALIDATION")
print("=" * 60)


customer_count_pass = (
    expected_customers == target_customers
)

product_count_pass = (
    expected_products == target_products
)

order_count_pass = (
    expected_orders == target_orders
)


print(
    "Customers:",
    "PASS" if customer_count_pass else "FAIL"
)

print(
    "Products :",
    "PASS" if product_count_pass else "FAIL"
)

print(
    "Orders   :",
    "PASS" if order_count_pass else "FAIL"
)


# ============================================================
# 5. CHECK DUPLICATE PRIMARY KEYS
# ============================================================

print("\n" + "=" * 60)
print("PRIMARY KEY VALIDATION")
print("=" * 60)


cursor.execute("""
    SELECT COUNT(*)
    FROM (
        SELECT customer_id
        FROM customers
        GROUP BY customer_id
        HAVING COUNT(*) > 1
    ) AS duplicates
""")

duplicate_customers = cursor.fetchone()[0]


cursor.execute("""
    SELECT COUNT(*)
    FROM (
        SELECT product_id
        FROM products
        GROUP BY product_id
        HAVING COUNT(*) > 1
    ) AS duplicates
""")

duplicate_products = cursor.fetchone()[0]


cursor.execute("""
    SELECT COUNT(*)
    FROM (
        SELECT order_id
        FROM orders
        GROUP BY order_id
        HAVING COUNT(*) > 1
    ) AS duplicates
""")

duplicate_orders = cursor.fetchone()[0]


print(
    "Duplicate customer IDs:",
    duplicate_customers
)

print(
    "Duplicate product IDs:",
    duplicate_products
)

print(
    "Duplicate order IDs:",
    duplicate_orders
)


# ============================================================
# 6. REFERENTIAL INTEGRITY VALIDATION
# ============================================================

print("\n" + "=" * 60)
print("REFERENTIAL INTEGRITY VALIDATION")
print("=" * 60)


# Orders with missing customers
cursor.execute("""
    SELECT COUNT(*)
    FROM orders o
    LEFT JOIN customers c
        ON o.customer_id = c.customer_id
    WHERE c.customer_id IS NULL
""")

orphan_customers = cursor.fetchone()[0]


# Orders with missing products
cursor.execute("""
    SELECT COUNT(*)
    FROM orders o
    LEFT JOIN products p
        ON o.product_id = p.product_id
    WHERE p.product_id IS NULL
""")

orphan_products = cursor.fetchone()[0]


print(
    "Orphan customer references:",
    orphan_customers
)

print(
    "Orphan product references:",
    orphan_products
)


# ============================================================
# 7. CHECK INVALID ORDER QUANTITIES
# ============================================================

print("\n" + "=" * 60)
print("ORDER DATA VALIDATION")
print("=" * 60)


cursor.execute("""
    SELECT COUNT(*)
    FROM orders
    WHERE quantity <= 0
""")

invalid_quantities = cursor.fetchone()[0]


print(
    "Invalid quantities:",
    invalid_quantities
)


# ============================================================
# 8. FINAL VALIDATION
# ============================================================

all_checks_passed = (
    customer_count_pass
    and product_count_pass
    and order_count_pass
    and duplicate_customers == 0
    and duplicate_products == 0
    and duplicate_orders == 0
    and orphan_customers == 0
    and orphan_products == 0
    and invalid_quantities == 0
)


print("\n" + "=" * 60)
print("FINAL MIGRATION VALIDATION")
print("=" * 60)


if all_checks_passed:

    print("\n✓ ALL VALIDATION CHECKS PASSED")
    print("✓ Source and target counts match")
    print("✓ No duplicate primary keys")
    print("✓ No orphan customer references")
    print("✓ No orphan product references")
    print("✓ No invalid order quantities")

else:

    print("\n✗ VALIDATION FAILED")
    print("Please investigate the failed checks.")


# ============================================================
# 9. CLOSE CONNECTION
# ============================================================

cursor.close()
connection.close()

print("\nMySQL connection closed.")