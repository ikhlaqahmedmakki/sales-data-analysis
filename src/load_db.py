import os
import sqlite3
import pandas as pd

def load_database():
    os.makedirs('db', exist_ok=True)
    db_path = 'db/sales.db'
    
    if os.path.exists(db_path):
        os.remove(db_path)
        
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("PRAGMA foreign_keys = ON;")
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_name TEXT UNIQUE NOT NULL,
        category TEXT NOT NULL
    );
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id TEXT PRIMARY KEY,
        region TEXT NOT NULL
    );
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY,
        order_date TEXT NOT NULL,
        customer_id TEXT NOT NULL,
        product_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        unit_price REAL NOT NULL,
        discount REAL NOT NULL,
        payment_method TEXT NOT NULL,
        revenue REAL NOT NULL,
        FOREIGN KEY (customer_id) REFERENCES customers (customer_id),
        FOREIGN KEY (product_id) REFERENCES products (product_id)
    );
    """)
    
    conn.commit()
    
    df = pd.read_csv('data/processed/sales_clean.csv')
    
    # Insert unique products with duplicates dropped on product_name
    products_df = df[['product', 'category']].drop_duplicates(subset=['product']).reset_index(drop=True)
    products_df.columns = ['product_name', 'category']
    products_df.to_sql('products', conn, if_exists='append', index=False)
    
    prod_lookup = pd.read_sql("SELECT product_id, product_name FROM products", conn)
    prod_map = dict(zip(prod_lookup['product_name'], prod_lookup['product_id']))
    
    # Insert unique customers
    customers_df = df[['customer_id', 'region']].drop_duplicates(subset=['customer_id']).reset_index(drop=True)
    customers_df.to_sql('customers', conn, if_exists='append', index=False)
    
    df['product_id'] = df['product'].map(prod_map)
    orders_df = df[[
        'order_id', 'order_date', 'customer_id', 'product_id', 
        'quantity', 'unit_price', 'discount', 'payment_method', 'revenue'
    ]]
    
    orders_df.to_sql('orders', conn, if_exists='append', index=False)
    
    conn.commit()
    conn.close()
    print("Database loaded successfully at db/sales.db with normalized tables.")

if __name__ == '__main__':
    load_database()

