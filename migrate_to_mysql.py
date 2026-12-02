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
print("MYSQL CONNECTION SUCCESSFUL")
print("=" * 60)


# ============================================================
# 2. CLEAR TARGET TABLES
# ============================================================

print("\nClearing existing target tables...")

cursor.execute("DELETE FROM orders")
cursor.execute("DELETE FROM products")
cursor.execute("DELETE FROM customers")

connection.commit()

print("Target tables cleared.")

# ============================================================
# 2. LOAD CLEANED CSV FILES
# ============================================================

customers = pd.read_csv(
    "data/cleaned/customers_clean.csv"
)

products = pd.read_csv(
    "data/cleaned/products_clean.csv"
)

orders = pd.read_csv(
    "data/cleaned/orders_clean.csv"
)

print("\nCleaned data loaded:")
print("Customers:", len(customers))
print("Products :", len(products))
print("Orders   :", len(orders))


# ============================================================
# 3. INSERT CUSTOMERS
# ============================================================

customer_query = """
INSERT INTO customers
(
    customer_id,
    customer_name,
    email,
    city
)
VALUES (%s, %s, %s, %s)
"""

customer_data = [
    (
        int(row["customer_id"]),
        row["customer_name"],
        None if pd.isna(row["email"]) else row["email"],
        row["city"]
    )
    for _, row in customers.iterrows()
]

cursor.executemany(
    customer_query,
    customer_data
)

print(
    "\nCustomers migrated:",
    cursor.rowcount
)


# ============================================================
# 4. INSERT PRODUCTS
# ============================================================

product_query = """
INSERT INTO products
(
    product_id,
    product_name,
    category,
    price
)
VALUES (%s, %s, %s, %s)
"""

product_data = [
    (
        int(row["product_id"]),
        row["product_name"],
        row["category"],
        float(row["price"])
    )
    for _, row in products.iterrows()
]

cursor.executemany(
    product_query,
    product_data
)

print(
    "Products migrated:",
    cursor.rowcount
)


# ============================================================
# 5. INSERT ORDERS
# ============================================================

order_query = """
INSERT INTO orders
(
    order_id,
    customer_id,
    product_id,
    quantity,
    order_date
)
VALUES (%s, %s, %s, %s, %s)
"""

order_data = [
    (
        int(row["order_id"]),
        int(row["customer_id"]),
        int(row["product_id"]),
        int(row["quantity"]),
        row["order_date"]
    )
    for _, row in orders.iterrows()
]

cursor.executemany(
    order_query,
    order_data
)

print(
    "Orders migrated:",
    cursor.rowcount
)


# ============================================================
# 6. COMMIT TRANSACTION
# ============================================================

connection.commit()

print("\n" + "=" * 60)
print("DATA MIGRATION COMPLETED SUCCESSFULLY")
print("=" * 60)


# ============================================================
# 7. CLOSE CONNECTION
# ============================================================

cursor.close()
connection.close()

print("\nMySQL connection closed.")