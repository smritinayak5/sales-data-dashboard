import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

# Generate dates for 3 years (2023-2025)
start_date = datetime(2023, 1, 1)
end_date = datetime(2025, 12, 31)
date_range = pd.date_range(start=start_date, end=end_date, freq='D')

# Create 50,000+ rows (multiple entries per day)
num_days = len(date_range)
entries_per_day = 50  # This will give ~54,750 rows (365*3*50)

# Product categories
categories = ['Electronics', 'Clothing', 'Books', 'Home & Living', 'Sports', 
              'Food & Beverages', 'Health & Beauty', 'Automotive', 'Garden', 'Toys']

# Regions
regions = ['North', 'South', 'East', 'West', 'Central']

# Customer segments
segments = ['Retail', 'Wholesale', 'Corporate', 'Online', 'Distributor']

# Products in each category
products = {
    'Electronics': ['Laptop', 'Smartphone', 'Tablet', 'Headphones', 'Monitor'],
    'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Shoes', 'Dress'],
    'Books': ['Fiction', 'Non-Fiction', 'Textbook', 'Comic', 'Biography'],
    'Home & Living': ['Sofa', 'Table', 'Chair', 'Lamp', 'Bed'],
    'Sports': ['Ball', 'Racket', 'Shoes', 'Jersey', 'Bag'],
    'Food & Beverages': ['Chips', 'Soda', 'Juice', 'Coffee', 'Tea'],
    'Health & Beauty': ['Shampoo', 'Soap', 'Lotion', 'Perfume', 'Cream'],
    'Automotive': ['Tire', 'Battery', 'Oil', 'Filter', 'Brake'],
    'Garden': ['Seeds', 'Soil', 'Plant', 'Trowel', 'Gloves'],
    'Toys': ['Doll', 'Car', 'Blocks', 'Game', 'Puzzle']
}

# Generate data
data = []
for date in date_range:
    for _ in range(entries_per_day):
        category = np.random.choice(categories)
        product = np.random.choice(products[category])
        region = np.random.choice(regions)
        segment = np.random.choice(segments)
        
        # Generate sales amount (base price varies by category)
        base_price = {
            'Electronics': 500,
            'Clothing': 80,
            'Books': 30,
            'Home & Living': 200,
            'Sports': 100,
            'Food & Beverages': 15,
            'Health & Beauty': 25,
            'Automotive': 150,
            'Garden': 40,
            'Toys': 25
        }
        
        units_sold = np.random.randint(1, 50)
        unit_price = np.random.uniform(base_price[category] * 0.7, base_price[category] * 1.3)
        sales = units_sold * unit_price
        
        # Profit margin varies by category
        margin_base = {
            'Electronics': 0.30,
            'Clothing': 0.40,
            'Books': 0.25,
            'Home & Living': 0.35,
            'Sports': 0.30,
            'Food & Beverages': 0.20,
            'Health & Beauty': 0.45,
            'Automotive': 0.25,
            'Garden': 0.30,
            'Toys': 0.35
        }
        profit_margin = np.random.uniform(margin_base[category] - 0.05, margin_base[category] + 0.05)
        profit_margin = np.clip(profit_margin, 0.10, 0.60)
        
        profit = sales * profit_margin
        
        # Customer satisfaction score
        satisfaction = np.random.randint(1, 6)
        
        data.append({
            'Date': date,
            'Category': category,
            'Product': product,
            'Region': region,
            'Customer_Segment': segment,
            'Units_Sold': units_sold,
            'Unit_Price': round(unit_price, 2),
            'Sales': round(sales, 2),
            'Profit_Margin': round(profit_margin, 3),
            'Profit': round(profit, 2),
            'Satisfaction_Score': satisfaction,
            'Payment_Method': np.random.choice(['Cash', 'Credit Card', 'Debit Card', 'Online', 'Gift Card']),
            'Discount_Applied': np.random.choice([0, 5, 10, 15, 20, 25]),
            'Customer_Age': np.random.randint(18, 70),
            'Gender': np.random.choice(['Male', 'Female']),
            'Order_Status': np.random.choice(['Completed', 'Pending', 'Cancelled', 'Refunded'], p=[0.85, 0.05, 0.05, 0.05])
        })

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv('sales_data_50000_rows.csv', index=False)

print(f"✅ CSV created with {len(df)} rows")
print(f"📊 File saved as: sales_data_50000_rows.csv")
print(f"📅 Date range: {df['Date'].min()} to {df['Date'].max()}")
print(f"📁 Columns: {', '.join(df.columns)}")