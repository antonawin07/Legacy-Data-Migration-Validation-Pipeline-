import pandas as pd
import numpy as np
import random
import os

# Reproducible data
random.seed(42)
np.random.seed(42)

# Create data folder
os.makedirs("data", exist_ok=True)


# ============================================================
# 1. CUSTOMERS DATA
# ============================================================

first_names = [
    "Rahul", "Priya", "Amit", "Neha", "Rohan",
    "Anjali", "Arjun", "Sneha", "Vikash", "Pooja",
    "Karan", "Simran", "Aditya", "Nisha", "Varun",
    "Shreya", "Akash", "Kavya", "Manish", "Riya"
]

last_names = [
    "Sharma", "Singh", "Kumar", "Verma", "Gupta",
    "Patel", "Mehta", "Joshi", "Mishra", "Agarwal",
    "Malhotra", "Chopra", "Reddy", "Iyer", "Shah"
]

cities = [
    "Delhi",
    "Mumbai",
    "Bangalore",
    "Chennai",
    "Hyderabad",
    "Pune",
    "Kolkata",
    "Jaipur",
    "Lucknow",
    "Noida",
    "Gurgaon",
    "Ahmedabad"
]

customers = []

for customer_id in range(1001, 2001):

    first = random.choice(first_names)
    last = random.choice(last_names)

    name = f"{first} {last}"

    email = (
        name.lower().replace(" ", ".")
        + str(customer_id)
        + "@gmail.com"
    )

    city = random.choice(cities)

    customers.append([
        customer_id,
        name,
        email,
        city
    ])


customers = pd.DataFrame(
    customers,
    columns=[
        "customer_id",
        "customer_name",
        "email",
        "city"
    ]
)


# ---------------- INTENTIONAL DATA ISSUES ----------------

# Missing emails
missing_email_ids = random.sample(
    list(customers.index),
    20
)

customers.loc[missing_email_ids, "email"] = None


# Inconsistent city names
city_changes = {
    "Delhi": "delhi",
    "Mumbai": "mumbai ",
    "Bangalore": "BANGALORE",
    "Chennai": "chennai ",
    "Hyderabad": "HYDERABAD"
}

for index in random.sample(list(customers.index), 50):

    current_city = customers.loc[index, "city"]

    if current_city in city_changes:
        customers.loc[index, "city"] = city_changes[current_city]


# Duplicate customers
duplicate_rows = customers.sample(
    10,
    random_state=42
)

customers = pd.concat(
    [customers, duplicate_rows],
    ignore_index=True
)


customers.to_csv(
    "data/customers.csv",
    index=False
)


# ============================================================
# 2. PRODUCTS DATA
# ============================================================

product_names = [
    "Laptop",
    "Smartphone",
    "Tablet",
    "Headphones",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Smartwatch",
    "Power Bank",
    "USB Cable",
    "Webcam",
    "Speaker",
    "Printer",
    "External SSD",
    "Hard Drive",
    "Gaming Mouse",
    "Gaming Keyboard",
    "Router",
    "Graphics Tablet",
    "Microphone"
]

categories = [
    "Electronics",
    "Computers",
    "Accessories",
    "Audio",
    "Gaming"
]

products = []

for product_id in range(1, 201):

    product_name = random.choice(product_names)

    category = random.choice(categories)

    price = round(
        random.uniform(500, 100000),
        2
    )

    products.append([
        product_id,
        product_name,
        category,
        price
    ])


products = pd.DataFrame(
    products,
    columns=[
        "product_id",
        "product_name",
        "category",
        "price"
    ]
)


# Invalid prices
invalid_price_indices = random.sample(
    list(products.index),
    5
)

products.loc[
    invalid_price_indices,
    "price"
] = -random.randint(100, 1000)


# Missing category
missing_category_indices = random.sample(
    list(products.index),
    5
)

products.loc[
    missing_category_indices,
    "category"
] = None


products.to_csv(
    "data/products.csv",
    index=False
)


# ============================================================
# 3. ORDERS DATA
# ============================================================

orders = []

for order_id in range(50001, 55001):

    customer_id = random.randint(1001, 2000)

    product_id = random.randint(1, 200)

    quantity = random.randint(1, 5)

    date = pd.Timestamp(
        "2025-01-01"
    ) + pd.Timedelta(
        days=random.randint(0, 364)
    )

    orders.append([
        order_id,
        customer_id,
        product_id,
        quantity,
        date.strftime("%Y-%m-%d")
    ])


orders = pd.DataFrame(
    orders,
    columns=[
        "order_id",
        "customer_id",
        "product_id",
        "quantity",
        "order_date"
    ]
)


# ============================================================
# INTENTIONAL ORDER DATA ISSUES
# ============================================================

# Invalid customer IDs
invalid_customer_indices = random.sample(
    list(orders.index),
    30
)

orders.loc[
    invalid_customer_indices,
    "customer_id"
] = np.random.randint(
    9000,
    9999,
    size=30
)


# Invalid product IDs
invalid_product_indices = random.sample(
    list(orders.index),
    20
)

orders.loc[
    invalid_product_indices,
    "product_id"
] = np.random.randint(
    500,
    600,
    size=20
)


# Invalid quantities
invalid_quantity_indices = random.sample(
    list(orders.index),
    15
)

orders.loc[
    invalid_quantity_indices,
    "quantity"
] = 0


# Duplicate orders
duplicate_orders = orders.sample(
    15,
    random_state=42
)

orders = pd.concat(
    [orders, duplicate_orders],
    ignore_index=True
)


orders.to_csv(
    "data/orders.csv",
    index=False
)


# ============================================================
# SUMMARY
# ============================================================

print("=" * 50)
print("LEGACY DATA GENERATED SUCCESSFULLY")
print("=" * 50)

print(f"Customers : {len(customers)}")
print(f"Products  : {len(products)}")
print(f"Orders    : {len(orders)}")

print("\nFiles created:")
print("1. data/customers.csv")
print("2. data/products.csv")
print("3. data/orders.csv")

print("\nIntentional data quality issues:")
print("- Missing customer emails")
print("- Duplicate customers")
print("- Inconsistent city names")
print("- Invalid product prices")
print("- Missing product categories")
print("- Invalid customer IDs in orders")
print("- Invalid product IDs in orders")
print("- Invalid order quantities")
print("- Duplicate orders")

print("=" * 50)