import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data = {
    'Order_Date': pd.date_range(start='2023-01-01', periods=100, freq='D'),
    'Category': [np.random.choice(['Electronics', 'Clothing', 'Home Decor', 'Books']) for _ in range(100)],
    'Quantity': np.random.randint(1, 10, 100),
    'Price_Each': np.random.uniform(10, 500, 100)
}
df = pd.DataFrame(data)


df['Total_Sales'] = df['Quantity'] * df['Price_Each']


category_analysis = df.groupby('Category')['Total_Sales'].sum().sort_values(ascending=False)


plt.figure(figsize=(10, 6))


category_analysis.plot(kind='bar', color='skyblue', edgecolor='navy')

plt.title('Total Revenue by Product Category', fontsize=14)
plt.xlabel('Category', fontsize=12)
plt.ylabel('Total Sales ($)', fontsize=12)
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.tight_layout()
plt.show()
print("--- Sales Summary ---")
print(category_analysis)