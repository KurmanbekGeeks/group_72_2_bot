table_products = """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        photo TEXT,
        product_id INTEGER NOT NULL
    ) 
"""

insert_product = "INSERT INTO products (name, price, photo, product_id) VALUES (?, ?, ?, ?)"


table_products_detail = """
    CREATE TABLE IF NOT EXISTS products_detail (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        description TEXT,
        product_id INTEGER NOT NULL
    )
"""

insert_product_detail = 'INSERT INTO products_detail (category, description, product_id) VALUES (?, ?, ?)'


get_products = """
SELECT name, price, description, category, pr.product_id, pr.photo 
FROM products pr
INNER JOIN products_detail prd on pr.product_id = prd.product_id;
"""

update_product = 'UPDATE {table} SET {field} = ? WHERE product_id = ?'
