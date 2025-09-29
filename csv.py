import pandas as pd
import matplotlib.pyplot as plt
plt.style.use('ggplot')
data = {
    'Date': ['2023-01-01', '2023-01-01', '2023-01-02', '2023-01-02', '2023-01-03', '2023-01-03'],
    'Product': ['Laptop', 'Phone', 'Laptop', 'Tablet', 'Phone', 'Tablet'],
    'Region': ['North', 'South', 'North', 'East', 'West', 'South'],
    'Sales': [1000, 500, 1200, 300, 600, 400],
    'Quantity': [2, 5, 3, 4, 6, 2]
}
df = pd.DataFrame(data)
df.to_csv('sales_data.csv', index=False)
print("Sample CSV file created successfully.")
try:
    df = pd.read_csv('sales_data.csv')
    # Display the first few rows to verify loading
    print("\nFirst few rows of the data:")
    print(df.head())
except FileNotFoundError:
    print("Error: 'sales_data.csv' not found. Ensure the file exists or was created.")
print("\nDataset Info:")
df.info()
print("\nBasic Statistics:")
print(df.describe())
sales_by_product = df.groupby('Product')['Sales'].sum().reset_index()
print("\nTotal Sales by Product:")
print(sales_by_product)
sales_by_region = df.groupby('Region')['Sales'].sum().reset_index()
print("\nTotal Sales by Region:")
print(sales_by_region)
plt.figure(figsize=(8, 6))
plt.bar(sales_by_product['Product'], sales_by_product['Sales'])
plt.title('Total Sales by Product')
plt.xlabel('Product')
plt.ylabel('Total Sales ($)')
plt.show()
plt.figure(figsize=(8, 6))
plt.bar(sales_by_region['Region'], sales_by_region['Sales'])
plt.title('Total Sales by Region')
plt.xlabel('Region')
plt.ylabel('Total Sales ($)')
plt.show()
total_sales = df['Sales'].sum()
print(f"\nOverall Total Sales: ${total_sales}")
correlation = df['Sales'].corr(df['Quantity'])
print(f"Correlation between Sales and Quantity: {correlation:.2f}")
print("\nKey Insights:")
print("- Laptops have the highest sales.")
print("- North region leads in total sales.")
