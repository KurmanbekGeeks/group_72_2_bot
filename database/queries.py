table_products = """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        description TEXT,
        photo TEXT
    ) 
"""

insert_product = "INSERT INTO products (name, price, description, photo) VALUES (?, ?, ?, ?)"