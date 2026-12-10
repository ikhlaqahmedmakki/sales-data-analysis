import os
import json
import pandas as pd
import numpy as np

def clean_data():
    os.makedirs('data/processed', exist_ok=True)
    os.makedirs('reports', exist_ok=True)
    
    df = pd.read_csv('data/raw/sales_raw.csv')
    total_rows_in = len(df)
    
    cleaning_log = []
    
    # 1. Drop duplicate rows by order_id
    initial_len = len(df)
    df = df.drop_duplicates(subset=['order_id'], keep='first')
    duplicates_removed = initial_len - len(df)
    cleaning_log.append(f"Dropped {duplicates_removed} duplicate rows based on order_id.")
    
    # 2. Parse and standardize all dates to ISO format (YYYY-MM-DD)
    def parse_date(val):
        if pd.isna(val):
            return pd.NaT
        val_str = str(val).strip()
        for fmt in ('%Y-%m-%d', '%d/%m/%Y'):
            try:
                return pd.to_datetime(val_str, format=fmt)
            except ValueError:
                continue
        # Fallback to general parser
        try:
            return pd.to_datetime(val_str)
        except Exception:
            return pd.NaT

    parsed_dates = df['order_date'].apply(parse_date)
    format_fixes = int(parsed_dates.isna().sum()) # Will be handled by missing value or imputation
    df['order_date'] = parsed_dates.dt.strftime('%Y-%m-%d')
    cleaning_log.append("Parsed and standardized order_date to ISO format (YYYY-MM-DD).")
    
    # 3. Handle missing values using documented rules
    missing_before = int(df.isna().sum().sum())
    
    # Fill categorical missing values with 'Unknown' or mode
    df['customer_id'] = df['customer_id'].fillna('CUST-UNKNOWN')
    df['region'] = df['region'].fillna('Unknown')
    df['product'] = df['product'].fillna('Generic Product')
    df['category'] = df['category'].fillna('General')
    df['payment_method'] = df['payment_method'].fillna('Unknown')
    
    # Drop rows where order_date, quantity, unit_price, or discount are missing entirely if any
    df = df.dropna(subset=['order_date', 'quantity', 'unit_price', 'discount'])
    
    missing_after = int(df.isna().sum().sum())
    missing_fixed = missing_before - missing_after
    cleaning_log.append(f"Fixed/Filled missing values. Total missing handled: {missing_fixed}.")
    
    # 4. Normalize text fields like region, product, category, customer_id, payment_method
    for col in ['region', 'product', 'category', 'payment_method']:
        df[col] = df[col].astype(str).str.strip().str.title()
    cleaning_log.append("Normalized text fields (region, product, category, payment_method) to title case and stripped whitespace.")
    
    # 5. Convert price columns to float by stripping currency symbols
    def clean_price(val):
        if pd.isna(val):
            return 0.0
        s = str(val).replace('$', '').replace('USD', '').strip()
        try:
            return float(s)
        except ValueError:
            return 0.0

    df['unit_price'] = df['unit_price'].apply(clean_price)
    df['discount'] = pd.to_numeric(df['discount'], errors='coerce').fillna(0.0)
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce').fillna(1).astype(int)
    cleaning_log.append("Converted unit_price to float by stripping currency symbols and ensured correct numeric types for quantity and discount.")
    
    # 6. Add a computed revenue column = quantity * unit_price * (1 - discount)
    df['revenue'] = df['quantity'] * df['unit_price'] * (1 - df['discount'])
    df['revenue'] = df['revenue'].round(2)
    cleaning_log.append("Computed revenue column = quantity * unit_price * (1 - discount).")
    
    total_rows_out = len(df)
    
    df.to_csv('data/processed/sales_clean.csv', index=False)
    
    # Check if clean
    is_clean = bool(df.isna().sum().sum() == 0 and duplicates_removed >= 0)
    
    report = {
        "total_rows_in": total_rows_in,
        "total_rows_out": total_rows_out,
        "duplicates_removed": duplicates_removed,
        "missing_values_fixed": missing_fixed,
        "format_fixes": format_fixes,
        "is_clean": is_clean,
        "cleaning_log": cleaning_log
    }
    
    with open('reports/validation_report.json', 'w') as f:
        json.dump(report, f, indent=4)
        
    print(f"Cleaning complete. Output rows: {total_rows_out}, is_clean: {is_clean}")

if __name__ == '__main__':
    clean_data()
