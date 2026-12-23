import sqlite3

conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

# Create Tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT,
    amount REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    price REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS order_items (
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
""")

# Insert Sample Data
cursor.executemany(
    "INSERT OR IGNORE INTO customers VALUES (?, ?, ?)",
    [
        (1, "Amit", "Surat"),
        (2, "Neha", "Ahmedabad"),
        (3, "Rahul", "Vadodara"),
        (4, "Priya", "Surat"),
        (5, "Karan", "Mumbai")
    ]
)

cursor.executemany(
    "INSERT OR IGNORE INTO orders VALUES (?, ?, ?, ?)",
    [
        (101, 1, "2026-01-15", 30000),
        (102, 1, "2026-02-10", 25000),
        (103, 2, "2026-01-20", 40000),
        (104, 3, "2026-02-05", 15000),
        (105, 4, "2026-03-12", 60000),
        (106, 2, "2026-03-18", 20000)
    ]
)

cursor.executemany(
    "INSERT OR IGNORE INTO products VALUES (?, ?, ?)",
    [
        (1, "Laptop", 50000),
        (2, "Mobile", 20000),
        (3, "Headphones", 3000),
        (4, "Keyboard", 1500)
    ]
)

cursor.executemany(
    "INSERT OR IGNORE INTO order_items VALUES (?, ?, ?)",
    [
        (101, 1, 1),
        (101, 2, 1),
        (102, 2, 2),
        (103, 1, 1),
        (103, 3, 2),
        (104, 3, 5),
        (105, 1, 1),
        (105, 2, 1),
        (106, 4, 4)
    ]
)

conn.commit()

# TASK 1: Total Orders Per Customer
print("\n===== TASK 1: TOTAL ORDERS PER CUSTOMER =====")

cursor.execute("""
SELECT c.name, COUNT(o.order_id)
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.name
""")

for row in cursor.fetchall():
    print(row)

# TASK 2: Customers Who Never Placed an Order
print("\n===== TASK 2: CUSTOMERS WITHOUT ORDERS =====")

cursor.execute("""
SELECT c.name
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL
""")

for row in cursor.fetchall():
    print(row)

# TASK 3: Highest Selling Product
print("\n===== TASK 3: HIGHEST SELLING PRODUCT =====")

cursor.execute("""
SELECT p.product_name, SUM(oi.quantity) AS total_sold
FROM products p
JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name
ORDER BY total_sold DESC
LIMIT 1
""")

for row in cursor.fetchall():
    print(row)

# TASK 4: Monthly Sales Report
print("\n===== TASK 4: MONTHLY SALES REPORT =====")

cursor.execute("""
SELECT strftime('%Y-%m', order_date), SUM(amount)
FROM orders
GROUP BY strftime('%Y-%m', order_date)
ORDER BY strftime('%Y-%m', order_date)
""")

for row in cursor.fetchall():
    print(row)

# TASK 5: Customers With Total Purchase > 50000
print("\n===== TASK 5: CUSTOMERS ABOVE 50000 =====")

cursor.execute("""
SELECT c.name, SUM(o.amount) AS total_purchase
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.name
HAVING SUM(o.amount) > 50000
""")

for row in cursor.fetchall():
    print(row)

# TASK 6: Top 3 Cities By Revenue
print("\n===== TASK 6: TOP 3 CITIES BY REVENUE =====")

cursor.execute("""
SELECT c.city, SUM(o.amount) AS revenue
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.city
ORDER BY revenue DESC
LIMIT 3
""")

for row in cursor.fetchall():
    print(row)

conn.close()