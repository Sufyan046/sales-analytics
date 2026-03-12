import numpy as np

 
products = ["Laptop", "Phone", "Tablet", "Headphones", "Smartwatch"]
months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

sales = np.array([
    [120,130,140,150,160,170,180,190,200,210,220,230],  # Laptop
    [200,210,220,230,240,250,260,270,280,290,300,310],  # Phone
    [150,145,140,135,130,125,120,115,110,105,100,95],   # Tablet
    [80,90,85,95,100,110,120,130,140,150,160,170],      # Headphones
    [60,70,75,80,85,90,95,100,105,110,115,120]          # Smartwatch
])

print("\nSALES MATRIX (Products × Months)")
print(sales)


print("\n--- Total Yearly Sales for Each Product ---")

yearly_sales = np.sum(sales, axis=1)

for i in range(len(products)):
    print(products[i], ":", yearly_sales[i])


print("\n--- Monthly Total Sales ---")

monthly_sales = np.sum(sales, axis=0)

for i in range(len(months)):
    print(months[i], ":", monthly_sales[i])


print("\n--- Best Selling Product ---")

best_product_index = np.argmax(yearly_sales)
print("Best Selling Product:", products[best_product_index])


print("\n--- Best Sales Month ---")

best_month_index = np.argmax(monthly_sales)
print("Best Sales Month:", months[best_month_index])



print("\n--- Mean Sales per Product ---")

mean_sales = np.mean(sales, axis=1)

for i in range(len(products)):
    print(products[i], "Average:", round(mean_sales[i],2))


print("\n--- Standard Deviation of Sales ---")

std_sales = np.std(sales, axis=1)

for i in range(len(products)):
    print(products[i], "Std Dev:", round(std_sales[i],2))


print("\n--- Growth Percentage Between Months ---")

growth = np.diff(sales) / sales[:, :-1] * 100

for i in range(len(products)):
    print("\nGrowth for", products[i], ":")
    print(np.round(growth[i],2))


print("\n--- Products with Declining Sales ---")

for i in range(len(products)):
    if np.all(np.diff(sales[i]) < 0):
        print(products[i], "has continuously declining sales")


print("\n--- Top 3 Sales Months ---")

top3 = np.argsort(monthly_sales)[-3:]

for i in top3:
    print(months[i], ":", monthly_sales[i])


print("\n--- Predicted Next Month Sales (Average Growth Method) ---")

avg_growth = np.mean(np.diff(sales), axis=1)

predicted_sales = sales[:, -1] + avg_growth

for i in range(len(products)):
    print(products[i], "Predicted Sales:", round(predicted_sales[i],2))



print("\n--- First 6 Months Sales ---")
first_half = sales[:, :6]
print(first_half)

print("\n--- Last 6 Months Sales ---")
second_half = sales[:, 6:]
print(second_half)