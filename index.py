import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="darkgrid")

def visualize_sales_data():
    # Load dataset
    sales_data = pd.read_csv('sales_data.csv')
    sales_data.columns = sales_data.columns.str.strip()
    sales_data.fillna(0, inplace=True)
    
    # Convert invoice_date to datetime
    sales_data['invoice_date'] = pd.to_datetime(sales_data['invoice_date'], errors='coerce')
    
    # Create a total sales column
    sales_data['total_sales'] = sales_data['quantity'] * sales_data['price']

    # 1. Line chart - Sales trend over time (daily)
    daily_sales = sales_data.groupby('invoice_date')['total_sales'].sum().reset_index()
    plt.figure(figsize=(10, 5))
    plt.plot(daily_sales['invoice_date'], daily_sales['total_sales'], marker='o', linestyle='-')
    plt.title('Daily Sales Trend Over Time')
    plt.xlabel('Date')
    plt.ylabel('Total Sales')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('daily_sales_trend.png')
    plt.close()

    # 2. Bar chart - Average sales by category
    avg_sales_category = sales_data.groupby('category')['total_sales'].mean().sort_values()
    plt.figure(figsize=(8, 6))
    avg_sales_category.plot(kind='bar', color='skyblue')
    plt.title('Average Sales by Category')
    plt.xlabel('Category')
    plt.ylabel('Average Sales')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('avg_sales_by_category.png')
    plt.close()
    
    # 3. Histogram - Distribution of quantity sold
    plt.figure(figsize=(8, 5))
    plt.hist(sales_data['quantity'], bins=30, color='lightgreen', edgecolor='black')
    plt.title('Distribution of Quantity Sold')
    plt.xlabel('Quantity')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.savefig('quantity_distribution.png')
    plt.close()

    # 4. Scatter plot - Quantity vs Price relationship
    plt.figure(figsize=(8, 6))
    plt.scatter(sales_data['quantity'], sales_data['price'], alpha=0.6, c='coral', edgecolor='k')
    plt.title('Scatter Plot of Quantity vs Price')
    plt.xlabel('Quantity')
    plt.ylabel('Price')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('scatter_quantity_vs_price.png')
    plt.close()

def main():
    visualize_sales_data()

if __name__ == "__main__":
    main()
