# what is list
# A list is a collection of multiple values stored in a single variable.

# without a list
from matplotlib.pylab import average


mark1 = 90
mark2 = 85
mark3 = 78

# with a list
marks = [90, 85, 78]
print(marks)  # Output: [90, 85, 78]


# creating a different lists
numbers = [1, 2, 3, 4, 5]
names = ["Alice", "Bob", "Charlie"]
mixed_list = [1, "Hello", 3.14, True]
empty_list = []


#List indexing
marks = [85, 90, 78, 95]
print(marks[0])  # Output: 85
print(marks[1])  # Output: 90
print(marks[-1])  # Output: 95


# List slicing
# list_name[start:stop:step]

numbers = [10, 20, 30, 40, 50]

print(numbers[1:4]) #output: [20, 30, 40]
print(numbers[:3]) #output: [10, 20, 30]
print(numbers[2:5]) #output: [30, 40, 50]
print(numbers[::-1]) #output: [50, 40, 30, 20, 10]


# changing list elements
marks = [85, 90, 78, 95]
marks[2] = 80
print(marks)  # Output: [85, 90, 80, 95]


# Traversing a list
marks = [85, 90, 78, 95]
for mark in marks:
    print(mark) # Output: 85
                  #         90
                  #         78
                  #         95


# Useful built-in functions for lists:

marks = [85, 90, 75, 60, 95]

print(len(marks)) # Output: 5
print(sum(marks)) # Output: 405
print(max(marks)) # Output: 95
print(min(marks)) # Output: 60


# To calculate the average of the marks, we can use the sum() and len() functions together:
marks = [85, 90, 75, 60, 95]
average = sum(marks) / len(marks)
print(average) # Output: 81.0


# Real-world Data Science Example: Sales Data Analysis
sales = [1200, 1500, 900, 1800, 2100]

print("Total sales:", sum(sales)) # Output: Total sales: 7500
print("Average sales:", sum(sales)/len(sales)) # Output: Average sales: 1500.0
print("Highest sales:", max(sales)) # Output: Highest sales: 2100
print("Lowest sales:", min(sales)) # Output: Lowest sales: 900


