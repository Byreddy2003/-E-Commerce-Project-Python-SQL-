import sqlite3

# -----------------------------
# Database Connection
# -----------------------------
conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

# -----------------------------
# Create Tables
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    price REAL NOT NULL,
    stock INTEGER NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY(customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY(product_id) REFERENCES products(product_id)
)
""")

conn.commit()

# -----------------------------
# Functions
# -----------------------------
def add_customer():
    name = input("Enter customer name: ")
    email = input("Enter email: ")
    cursor.execute("INSERT INTO customers (name, email) VALUES (?, ?)", (name, email))
    conn.commit()
    print("Customer added successfully ✅")

def add_product():
    name = input("Enter product name: ")
    price = float(input("Enter price: "))
    stock = int(input("Enter stock: "))
    cursor.execute(
        "INSERT INTO products (product_name, price, stock) VALUES (?, ?, ?)",
        (name, price, stock)
    )
    conn.commit()
    print("Product added successfully ✅")

def view_products():
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    print("\nAvailable Products:")
    for p in products:
        print(p)

def place_order():
    customer_id = int(input("Enter customer ID: "))
    product_id = int(input("Enter product ID: "))
    quantity = int(input("Enter quantity: "))

    cursor.execute("SELECT stock FROM products WHERE product_id=?", (product_id,))
    stock = cursor.fetchone()

    if stock and stock[0] >= quantity:
        cursor.execute(
            "INSERT INTO orders (customer_id, product_id, quantity) VALUES (?, ?, ?)",
            (customer_id, product_id, quantity)
        )
        cursor.execute(
            "UPDATE products SET stock = stock - ? WHERE product_id=?",
            (quantity, product_id)
        )
        conn.commit()
        print("Order placed successfully 🛒")
    else:
        print("Not enough stock ❌")

def view_orders():
    cursor.execute("""
    SELECT o.order_id, c.name, p.product_name, o.quantity
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    JOIN products p ON o.product_id = p.product_id
    """)
    orders = cursor.fetchall()
    print("\nOrders:")
    for o in orders:
        print(o)

# -----------------------------
# Main Menu
# -----------------------------
while True:
    print("""
====== E-COMMERCE SYSTEM ======
1. Add Customer
2. Add Product
3. View Products
4. Place Order
5. View Orders
6. Exit
""")
    choice = input("Enter choice: ")

    if choice == "1":
        add_customer()
    elif choice == "2":
        add_product()
    elif choice == "3":
        view_products()
    elif choice == "4":
        place_order()
    elif choice == "5":
        view_orders()
    elif choice == "6":
        print("Thank you for using E-Commerce App 👋")
        break
    else:
        print("Invalid choice ❌")

conn.close()
