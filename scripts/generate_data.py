import os
import random
import pandas as pd
from datetime import datetime, timedelta

def generate_sales_data():
    random.seed(42)
    os.makedirs('data/raw', exist_ok=True)
    
    num_rows = 5000
    regions = ['North', 'South', 'East', 'West', 'NORTH', 'south ', 'east', 'WEST']
    categories = ['Electronics', 'Clothing', 'Home', 'Office']
    products_map = {
        'Electronics': ['Laptop', 'Phone', 'Tablet', 'Monitor'],
        'Clothing': ['Jacket', 'Shirt', 'Pants', 'Shoes'],
        'Home': ['Lamp', 'Rug', 'Chair', 'Desk'],
        'Office': ['Pen', 'Notebook', 'Stapler', 'Binder']
    }
    payment_methods = ['Credit Card', 'PayPal', 'Bank Transfer', 'Cash']
    
    start_date = datetime(2023, 1, 1)
    
    order_ids = [1000 + i for i in range(num_rows)]
    
    # Inject ~3% duplicate order_ids
    num_duplicates = int(num_rows * 0.03)
    duplicate_indices = random.sample(range(num_rows), num_duplicates)
    for idx in duplicate_indices:
        order_ids[idx] = order_ids[random.randint(0, num_rows - 1)]
        
    data = []
    for i in range(num_rows):
        order_id = order_ids[i]
        
        # Mixed date formats: YYYY-MM-DD and DD/MM/YYYY
        days_offset = random.randint(0, 700)
        dt = start_date + timedelta(days=days_offset)
        if i % 2 == 0:
            order_date = dt.strftime('%Y-%m-%d')
        else:
            order_date = dt.strftime('%d/%m/%Y')
            
        customer_id = f"CUST-{random.randint(100, 500)}"
        region = random.choice(regions)
        category = random.choice(categories)
        product = random.choice(products_map[category])
        quantity = random.randint(1, 10)
        
        # Prices stored as strings with currency symbols in some rows
        base_price = round(random.uniform(10.0, 1000.0), 2)
        if i % 5 == 0:
            unit_price = f"${base_price}"
        elif i % 7 == 0:
            unit_price = f"USD {base_price}"
        else:
            unit_price = str(base_price)
            
        discount = round(random.choice([0.0, 0.05, 0.1, 0.15, 0.2]), 2)
        payment_method = random.choice(payment_methods)
        
        data.append({
            'order_id': order_id,
            'order_date': order_date,
            'customer_id': customer_id,
            'region': region,
            'product': product,
            'category': category,
            'quantity': quantity,
            'unit_price': unit_price,
            'discount': discount,
            'payment_method': payment_method
        })
        
    df = pd.DataFrame(data)
    
    # Inject ~8% missing values in some rows across columns
    cols_to_mess = ['customer_id', 'region', 'product', 'category', 'unit_price', 'discount', 'payment_method']
    for col in cols_to_mess:
        missing_indices = random.sample(range(num_rows), int(num_rows * 0.08))
        df.loc[missing_indices, col] = None
        
    df.to_csv('data/raw/sales_raw.csv', index=False)
    print(f"Generated data/raw/sales_raw.csv with {len(df)} rows.")

if __name__ == '__main__':
    generate_sales_data()
