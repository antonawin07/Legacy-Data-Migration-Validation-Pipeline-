-- ============================================================
-- SQL VALIDATION & ANALYSIS QUERIES
-- SQL Data Migration & Validation Pipeline
-- ============================================================

USE migration_db;


-- ============================================================
-- 1. RECORD COUNT VALIDATION
-- ============================================================

-- Check number of migrated customers
SELECT COUNT(*) AS total_customers
FROM customers;


-- Check number of migrated products
SELECT COUNT(*) AS total_products
FROM products;


-- Check number of migrated orders
SELECT COUNT(*) AS total_orders
FROM orders;


-- ============================================================
-- 2. REFERENTIAL INTEGRITY VALIDATION
-- ============================================================

-- Check for orders with customers that do not exist
SELECT COUNT(*) AS orphan_customer_orders
FROM orders o
LEFT JOIN customers c
    ON o.customer_id = c.customer_id
WHERE c.customer_id IS NULL;


-- Check for orders with products that do not exist
SELECT COUNT(*) AS orphan_product_orders
FROM orders o
LEFT JOIN products p
    ON o.product_id = p.product_id
WHERE p.product_id IS NULL;


-- ============================================================
-- 3. VIEW MIGRATED ORDER DETAILS
-- ============================================================

SELECT
    o.order_id,
    c.customer_name,
    p.product_name,
    p.price,
    o.quantity,
    o.order_date,
    (p.price * o.quantity) AS order_value
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
JOIN products p
    ON o.product_id = p.product_id
LIMIT 10;


-- ============================================================
-- 4. TOTAL REVENUE
-- ============================================================

SELECT
    SUM(p.price * o.quantity) AS total_revenue
FROM orders o
JOIN products p
    ON o.product_id = p.product_id;


-- ============================================================
-- 5. REVENUE BY CITY
-- ============================================================

SELECT
    c.city,
    COUNT(o.order_id) AS total_orders,
    SUM(p.price * o.quantity) AS revenue
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
JOIN products p
    ON o.product_id = p.product_id
GROUP BY c.city
ORDER BY revenue DESC;


-- ============================================================
-- 6. TOP 10 CUSTOMERS BY SPENDING
-- ============================================================

SELECT
    c.customer_id,
    c.customer_name,
    SUM(p.price * o.quantity) AS total_spent
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
JOIN products p
    ON o.product_id = p.product_id
GROUP BY
    c.customer_id,
    c.customer_name
ORDER BY total_spent DESC
LIMIT 10;

-- ============================================================
-- 7. TOP 10 PRODUCTS BY REVENUE
-- ============================================================

SELECT
    p.product_id,
    p.product_name,
    p.category,
    SUM(o.quantity) AS units_sold,
    SUM(p.price * o.quantity) AS total_revenue
FROM orders o
JOIN products p
    ON o.product_id = p.product_id
GROUP BY
    p.product_id,
    p.product_name,
    p.category
ORDER BY total_revenue DESC
LIMIT 10;

-- ============================================================
-- 8. CUSTOMERS SPENDING ABOVE AVERAGE
-- ============================================================

WITH customer_spending AS (
    SELECT
        c.customer_id,
        c.customer_name,
        SUM(p.price * o.quantity) AS total_spent
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
    JOIN products p
        ON o.product_id = p.product_id
    GROUP BY
        c.customer_id,
        c.customer_name
)

SELECT
    customer_id,
    customer_name,
    total_spent
FROM customer_spending
WHERE total_spent > (
    SELECT AVG(total_spent)
    FROM customer_spending
)
ORDER BY total_spent DESC;


-- ============================================================
-- 9. RANK CUSTOMERS BY SPENDING
-- ============================================================

WITH customer_spending AS (
    SELECT
        c.customer_id,
        c.customer_name,
        SUM(p.price * o.quantity) AS total_spent
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
    JOIN products p
        ON o.product_id = p.product_id
    GROUP BY
        c.customer_id,
        c.customer_name
)

SELECT
    customer_id,
    customer_name,
    total_spent,
    RANK() OVER (
        ORDER BY total_spent DESC
    ) AS spending_rank
FROM customer_spending
ORDER BY spending_rank;


-- ============================================================
-- 10. MIGRATION RECONCILIATION
-- ============================================================

SELECT
    'customers' AS table_name,
    COUNT(*) AS migrated_records,
    1000 AS expected_records,
    CASE
        WHEN COUNT(*) = 1000
        THEN 'PASS'
        ELSE 'FAIL'
    END AS validation_status
FROM customers

UNION ALL

SELECT
    'products',
    COUNT(*),
    195,
    CASE
        WHEN COUNT(*) = 195
        THEN 'PASS'
        ELSE 'FAIL'
    END
FROM products

UNION ALL

SELECT
    'orders',
    COUNT(*),
    4820,
    CASE
        WHEN COUNT(*) = 4820
        THEN 'PASS'
        ELSE 'FAIL'
    END
FROM orders;