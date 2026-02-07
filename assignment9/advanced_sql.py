import sqlite3

# Task 1: Complex JOINs with Aggregation

conn = sqlite3.connect("../db/lesson.db")
conn.execute("PRAGMA foreign_keys = ON")
cur = conn.cursor()

print("connected to db!")

query = """
SELECT o.order_id,
SUM(li.quantity * p.price) AS total_price
FROM orders AS o 
JOIN line_items AS li ON li.order_id = o.order_id
JOIN products AS p ON p.product_id = li.product_id
GROUP BY o.order_id 
ORDER BY o.order_id 
LIMIT 5;
"""

cur.execute(query)
print(cur.fetchall())
conn.close()


# Task 2: Understanding Subqueries

conn = sqlite3.connect("../db/lesson.db")
conn.execute("PRAGMA foreign_keys = ON")
cur = conn.cursor()

query = """
SELECT c.customer_name,
AVG(order_totals.total_price) AS avg_total_price
FROM customers AS c
LEFT JOIN (
SELECT o.customer_id AS customer_id_b,
o.order_id,
AVG(li.quantity * p.price) AS total_price
FROM orders AS o
JOIN line_items AS li ON li.order_id = o.order_id
JOIN products AS p ON p.product_id = li.product_id
GROUP BY o.order_id) AS order_totals
ON c.customer_id = order_totals.customer_id_b
GROUP BY c.customer_id
"""

cur.execute(query)
print(cur.fetchall())
conn.close()


# Task 3: An Insert Transaction Based on Data
conn = sqlite3.connect("../db/lesson.db")
conn.execute("PRAGMA foreign_keys = 1")
cursor = conn.cursor()
try:

    cursor.execute(
        """
    SELECT customer_id FROM customers WHERE customer_name = 'Perez and Sons';
    """
    )
    customer_id = cursor.fetchone()[0]
    cursor.execute(
        """
    SELECT employee_id 
    FROM employees 
    WHERE first_name = 'Miranda' AND last_name = 'Harris'; 
    """
    )
    emp_id = cursor.fetchone()[0]

    cursor.execute(
        """
    INSERT INTO orders (customer_id, employee_id, date) VALUES (?, ?, CURRENT_DATE)
    RETURNING order_id;
    """,
        (customer_id, emp_id),
    )
    order_id = cursor.fetchone()[0]

    cursor.execute(
        """
    INSERT INTO line_items (order_id, product_id, quantity)
    SELECT ?, product_id, 10
    FROM products
    ORDER BY price ASC
    LIMIT 5;

    """,
        (order_id,),
    )

    cursor.execute(
        """
    SELECT li.line_item_id, li.quantity, p.product_name
    FROM line_items AS li
    JOIN products AS p 
    ON li.product_id = p.product_id
    WHERE li.order_id = ?
    """,
        (order_id,),
    )

    print("Inserted items:")
    for row in cursor.fetchall():
        print(row)

    conn.commit()
except Exception as e:
    conn.rollback()
    print(f"Error occured: {e}")
finally:
    conn.close()

# Task 4: Aggregation with HAVING

conn = sqlite3.connect("../db/lesson.db")
conn.execute("PRAGMA foreign_keys = ON")
cur = conn.cursor()

query = """
SELECT o.order_id, (e.first_name || ' ' || e.last_name) AS employee_name,
COUNT(o.order_id) AS num_order
FROM orders AS o
JOIN employees AS e
ON e.employee_id = o.employee_id
GROUP BY e.employee_id
HAVING COUNT(o.order_id) > 5;
"""

cur.execute(query)
print(cur.fetchall())
conn.close()
