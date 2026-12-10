import os
import pandas as pd
import matplotlib.pyplot as plt

def generate_charts():
    os.makedirs('reports/charts', exist_ok=True)
    
    # Use clean style without emojis
    plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
    
    # Chart 1: Revenue by region bar chart
    df_region = pd.read_csv('reports/sql/revenue_by_region.csv')
    plt.figure(figsize=(8, 5))
    plt.bar(df_region['region'], df_region['total_revenue'], color='#2b5c8f', width=0.6)
    plt.title('Revenue by Region')
    plt.xlabel('Region')
    plt.ylabel('Total Revenue')
    plt.tight_layout()
    plt.savefig('reports/charts/revenue_by_region.png', dpi=300)
    plt.close()
    
    # Chart 2: Monthly revenue line chart
    df_monthly = pd.read_csv('reports/sql/monthly_revenue_trend.csv')
    plt.figure(figsize=(10, 5))
    plt.plot(df_monthly['month'], df_monthly['total_revenue'], marker='o', color='#2ca02c', linewidth=2)
    plt.title('Monthly Revenue Trend')
    plt.xlabel('Month')
    plt.ylabel('Total Revenue')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('reports/charts/monthly_revenue_trend.png', dpi=300)
    plt.close()
    
    # Chart 3: Top 5 products bar chart
    df_products = pd.read_csv('reports/sql/top_5_products.csv')
    plt.figure(figsize=(9, 5))
    plt.barh(df_products['product_name'][::-1], df_products['total_revenue'][::-1], color='#ff7f0e', height=0.6)
    plt.title('Top 5 Products by Revenue')
    plt.xlabel('Total Revenue')
    plt.ylabel('Product')
    plt.tight_layout()
    plt.savefig('reports/charts/top_5_products.png', dpi=300)
    plt.close()
    
    # Chart 4: Discount vs revenue scatter plot
    df_clean = pd.read_csv('data/processed/sales_clean.csv')
    plt.figure(figsize=(8, 5))
    plt.scatter(df_clean['discount'], df_clean['revenue'], alpha=0.4, color='#9467bd', edgecolors='none')
    plt.title('Discount vs Revenue')
    plt.xlabel('Discount Rate')
    plt.ylabel('Order Revenue')
    plt.tight_layout()
    plt.savefig('reports/charts/discount_vs_revenue.png', dpi=300)
    plt.close()
    
    print("All 4 charts generated successfully in reports/charts/.")

if __name__ == '__main__':
    generate_charts()
