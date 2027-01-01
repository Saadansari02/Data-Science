# Sales Data Cleaning and Analysis System
# Concepts: Lists, loops, conditions, list methods and data cleaning.

sales = [1200, -500, 1500, 1200, 0, 1800, -200, 2100, 1500]
cleaned_sales = []

for sale in sales:
    if sale > 0:
        cleaned_sales.append(sale)

print("----- Sales Data Analysis System -----")
print("Original Sales Data:", sales)
print(f"Valid Records: {len(cleaned_sales)}") # Output: 6
print(f"Invalid Records: {len(sales) - len(cleaned_sales)}") # Output: 3

cleaned_sales.sort(reverse=True)
print("Cleaned Sales Data:", cleaned_sales) # Output: Cleaned Sales Data: [2100, 1800, 1500, 1500, 1200, 1200]

print(f"Total Sales: {sum(cleaned_sales)}") # Output: Total Sales: 9300
print(f"Average Sales: {sum(cleaned_sales)/len(cleaned_sales):.2f}") # Output: Average Sales: 1550.00
print(f"Highest Sale: {max(cleaned_sales)}") # Output: Highest Sale: 2100
print(f"Lowest Sale: {min(cleaned_sales)}") # Output: Lowest Sale: 1200