import json
import os
import pandas as pd

def validate_pipeline():
    report_path = 'reports/validation_report.json'
    if not os.path.exists(report_path):
        raise FileNotFoundError(f"Validation report not found at {report_path}. Run clean pipeline first.")
        
    with open(report_path, 'r') as f:
        report = json.load(f)
        
    processed_path = 'data/processed/sales_clean.csv'
    if not os.path.exists(processed_path):
        raise FileNotFoundError(f"Cleaned dataset not found at {processed_path}.")
        
    df = pd.read_csv(processed_path)
    
    # Re-verify cleanliness constraints
    missing_count = int(df.isna().sum().sum())
    duplicate_count = int(df.duplicated(subset=['order_id']).sum())
    
    # Ensure is_clean is True only when zero missing or duplicate rows remain
    is_clean = (missing_count == 0) and (duplicate_count == 0) and report.get('is_clean', False)
    
    report['is_clean'] = is_clean
    report['current_missing_count'] = missing_count
    report['current_duplicate_count'] = duplicate_count
    
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=4)
        
    print(f"Validation report verified. is_clean: {is_clean}, Missing: {missing_count}, Duplicates: {duplicate_count}")

if __name__ == '__main__':
    validate_pipeline()
