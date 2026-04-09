"""
==========================================
MODULE 05: SQL for Data Engineer
==========================================

Topics:
- SELECT and filters
- JOINs
- Aggregations and GROUP BY
- Window Functions
- Subqueries
- CTEs (Common Table Expressions)
- Performance tips
"""

# ==========================================
# 1. BASIC SELECT
# ==========================================

-- Select all columns
SELECT * FROM sales;

-- Select specific columns
SELECT date, product, quantity, amount
FROM sales;

-- WHERE (filters)
SELECT * FROM sales
WHERE date >= '2024-01-01'
  AND amount > 100;

-- DISTINCT
SELECT DISTINCT client_id FROM sales;

-- LIMIT / TOP
SELECT * FROM sales LIMIT 10;
SELECT TOP 10 * FROM sales;  -- SQL Server

-- ORDER BY
SELECT * FROM sales
ORDER BY date DESC, amount ASC;

# ==========================================
# 2. JOINS
# ==========================================

-- INNER JOIN (intersection)
SELECT v.*, c.name AS client
FROM sales v
INNER JOIN clients c ON v.client_id = c.id;

-- LEFT JOIN (all from left + matched from right)
SELECT v.*, c.name AS client
FROM sales v
LEFT JOIN clients c ON v.client_id = c.id;

-- RIGHT JOIN (all from right + matched from left)
SELECT v.*, c.name AS client
FROM sales v
RIGHT JOIN clients c ON v.client_id = c.id;

-- FULL OUTER JOIN (all from both)
SELECT v.*, c.name AS client
FROM sales v
FULL OUTER JOIN clients c ON v.client_id = c.id;

-- Multiple JOINs
SELECT
    v.date,
    v.product,
    c.name AS client,
    c.city
FROM sales v
INNER JOIN clients c ON v.client_id = c.id
INNER JOIN products p ON v.product_id = p.id
WHERE c.city = 'São Paulo';

# ==========================================
# 3. GROUP BY AND AGGREGATIONS
# ==========================================

-- COUNT, SUM, AVG, MIN, MAX
SELECT
    client_id,
    COUNT(*) AS num_sales,
    SUM(amount) AS total_revenue,
    AVG(amount) AS average_ticket,
    MIN(amount) AS smallest_sale,
    MAX(amount) AS largest_sale
FROM sales
WHERE date >= '2024-01-01'
GROUP BY client_id
HAVING SUM(amount) > 1000  -- Filter after aggregation
ORDER BY SUM(amount) DESC;

-- COUNT with conditions (CASE WHEN)
SELECT
    COUNT(*) AS total_sales,
    COUNT(CASE WHEN amount > 100 THEN 1 END) AS sales_above_100,
    SUM(CASE WHEN amount > 100 THEN 1 ELSE 0 END) AS count_above_100
FROM sales;

-- GROUP BY with multiple columns
SELECT
    DATE_TRUNC('month', date) AS month,
    category,
    COUNT(*) AS num_sales,
    SUM(amount) AS revenue
FROM sales v
INNER JOIN products p ON v.product_id = p.id
GROUP BY 1, 2
ORDER BY 1, 2;

# ==========================================
# 4. WINDOW FUNCTIONS (Important!)
# ===========================================

-- ROW_NUMBER, RANK, DENSE_RANK
SELECT
    product,
    amount,
    ROW_NUMBER() OVER (ORDER BY amount DESC) AS position,
    RANK() OVER (ORDER BY amount DESC) AS rank,
    DENSE_RANK() OVER (ORDER BY amount DESC) AS dense_rank
FROM sales;

-- PARTITION BY (equivalent to GROUP BY but keeps all rows)
SELECT
    client_id,
    date,
    amount,
    SUM(amount) OVER (PARTITION BY client_id) AS total_client,
    AVG(amount) OVER (PARTITION BY client_id) AS average_client,
    COUNT(*) OVER (PARTITION BY client_id) AS num_purchases
FROM sales;

-- LAG and LEAD (previous and next value)
SELECT
    date,
    amount,
    LAG(amount, 1) OVER (ORDER BY date) AS previous_amount,
    LEAD(amount, 1) OVER (ORDER BY date) AS next_amount,
    amount - LAG(amount, 1) OVER (ORDER BY date) AS variation
FROM sales
ORDER BY date;

-- Running total (cumulative sum)
SELECT
    date,
    amount,
    SUM(amount) OVER (ORDER BY date) AS cumulative_total
FROM sales;

-- Percent of total
SELECT
    product,
    amount,
    amount * 100.0 / SUM(amount) OVER () AS percent_of_total
FROM sales;

# ==========================================
# 5. SUBQUERIES
# ==========================================

-- Subquery in WHERE
SELECT * FROM products
WHERE id IN (
    SELECT product_id
    FROM sales
    WHERE amount > 100
);

-- Subquery in FROM
SELECT month, average
FROM (
    SELECT
        DATE_TRUNC('month', date) AS month,
        AVG(amount) AS average
    FROM sales
    GROUP BY 1
) subquery
WHERE average > 50;

-- Scalar subquery (returns a single value)
SELECT
    p.name,
    p.price,
    (SELECT AVG(amount) FROM sales WHERE product_id = p.id) AS average_sales
FROM products p;

# ==========================================
# 6. CTEs (Common Table Expressions) - Pythonic SQL!
# ===========================================

-- Basic CTE
WITH sales_2024 AS (
    SELECT *
    FROM sales
    WHERE date >= '2024-01-01'
)
SELECT
    client_id,
    COUNT(*) AS num_sales
FROM sales_2024
GROUP BY client_id;

-- Multiple CTEs (chained)
WITH
sales_2024 AS (
    SELECT *
    FROM sales
    WHERE date >= '2024-01-01'
),
sales_by_client AS (
    SELECT
        client_id,
        SUM(amount) AS total,
        COUNT(*) AS num_purchases
    FROM sales_2024
    GROUP BY client_id
),
top_clients AS (
    SELECT client_id
    FROM sales_by_client
    WHERE total > 1000
)
SELECT
    c.name,
    sc.total,
    sc.num_purchases
FROM top_clients tc
INNER JOIN clients c ON tc.client_id = c.id
INNER JOIN sales_by_client sc ON tc.client_id = sc.client_id
ORDER BY sc.total DESC;

# ==========================================
# 7. DATA TYPES AND CAST
# ===========================================

-- Type conversion
SELECT
    amount,
    CAST(amount AS INTEGER) AS amount_int,
    amount::TEXT AS amount_text,  -- PostgreSQL
    TO_CHAR(amount, '999.99') AS formatted_amount,
    TO_DATE(date_str, 'YYYY-MM-DD') AS converted_date
FROM sales;

-- COALESCE (replaces nulls)
SELECT
    COALESCE(description, 'No description') AS description,
    COALESCE(price, 0) AS price
FROM products;

-- NULLIF (returns NULL if values are equal)
SELECT NULLIF(amount, 0) FROM sales;  -- If amount=0, returns NULL

-- CASE WHEN (if/else in SQL)
SELECT
    product,
    amount,
    CASE
        WHEN amount < 50 THEN 'Economical'
        WHEN amount < 100 THEN 'Intermediate'
        ELSE 'Premium'
    END AS category
FROM products;

# ==========================================
# 8. PERFORMANCE TIPS
# ===========================================

-- WHERE vs HAVING: use WHERE to filter BEFORE aggregation
-- BAD: SELECT client_id, SUM(amount) FROM sales GROUP BY client_id HAVING amount > 100
-- GOOD: SELECT client_id, SUM(amount) FROM sales WHERE amount > 100 GROUP BY client_id

-- Avoid SELECT * in production
-- Always specify the columns needed

-- Indexing
-- CREATE INDEX idx_sales_client ON sales(client_id);
-- CREATE INDEX idx_sales_date ON sales(date);

-- Avoid functions on indexed columns
-- BAD: WHERE YEAR(date) = 2024
-- GOOD: WHERE date >= '2024-01-01' AND date < '2025-01-01'

-- UNION vs UNION ALL: UNION ALL is faster (does not remove duplicates)

# ==========================================
# EXERCISES
# ===========================================

def exercise_1():
    """Write query to find top 5 clients by revenue"""
    query = """
    SELECT
        c.name,
        SUM(v.amount) AS total_revenue
    FROM sales v
    INNER JOIN clients c ON v.client_id = c.id
    GROUP BY c.name
    ORDER BY total_revenue DESC
    LIMIT 5;
    """
    return query

def exercise_2():
    """Write query to calculate month-over-month variation"""
    query = """
    WITH monthly AS (
        SELECT
            DATE_TRUNC('month', date) AS month,
            SUM(amount) AS revenue
        FROM sales
        GROUP BY 1
    )
    SELECT
        month,
        revenue,
        LAG(revenue) OVER (ORDER BY month) AS previous_month,
        revenue - LAG(revenue) OVER (ORDER BY month) AS variation
    FROM monthly
    ORDER BY month;
    """
    return query


if __name__ == "__main__":
    print("=" * 50)
    print("MODULE 05: SQL for Data Engineer")
    print("=" * 50)
    print(exercise_1())
    print("\n" + "="*50 + "\n")
    print(exercise_2())
