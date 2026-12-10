import os
import sqlite3
import pandas as pd

def run_analysis():
    os.makedirs('reports/sql', exist_ok=True)
    db_path = 'db/sales.db'
    
    conn = sqlite3.connect(db_path)
    
    with open('sql/queries.sql', 'r') as f:
        sql_content = f.read()
        
    # Split queries by semicolon
    raw_queries = [q.strip() for q in sql_content.split(';') if q.strip()]
    
    query_names = [
        'revenue_by_region',
        'top_5_products',
        'monthly_revenue_trend',
        'average_order_value',
        'discount_impact',
        'payment_method_share'
    ]
    
    for idx, query in enumerate(raw_queries):
        name = query_names[idx] if idx < len(query_names) else f'query_{idx+1}'
        df = pd.read_sql_query(query, conn)
        out_path = f'reports/sql/{name}.csv'
        df.to_csv(out_path, index=False)
        print(f"Saved query result to {out_path}")
        
    conn.close()
    print("All SQL analyses executed and saved successfully.")

if __name__ == '__main__':
    run_analysis()
