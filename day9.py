# Adding elements to a List

# A. append() Adds a single element at the end of the list.
numbers = [10, 20, 30]
numbers.append(40)
print(numbers)  # Output: [10, 20, 30, 40]

# B. insert() Adds an element at a specific index.
numbers = [10, 20, 30]
numbers.insert(1, 15)  # Insert 15 at index 1
print(numbers)  # Output: [10, 15, 20, 30]

# C. extend() Adds multiple elements from another iterable to the end of a list.
numbers = [10, 20, 30]
numbers.extend([40, 50, 60])  # Extend the list with another list
print(numbers)  # Output: [10, 20, 30, 40, 50, 60]


# Removing elements from a List

# A. remove() Removes the first occurrence of a specified value.
numbers = [10, 20, 30, 20]
numbers.remove(20)  # Remove the first occurrence of 20
print(numbers)  # Output: [10, 30, 20]

# B. pop() Removes and returns an element using its index.
numbers = [10, 20, 30, 40]
numbers.pop(1)  # Remove the element at index 1 (20)
print(numbers)  # Output: [10, 30, 40]
# If no index is provided, pop() removes the last element.


# C. clear() Removes all elements from a list.
numbers = [10, 20, 30]
numbers.clear()  
print(numbers)  # Output: []


# Sorting and reversing a List

# A. sort() Sorts the list in ascending order by default.
marks = [85, 92, 78, 90]
marks.sort()
print(marks)  # Output: [78, 85, 90, 92]

# for descending order
marks.sort(reverse=True)
print(marks)  # Output: [92, 90, 85, 78]

# B. reverse() Reverses the order of elements in the list.
marks = [85, 92, 78, 90]
marks.reverse()
print(marks)  # Output: [90, 78, 92, 85]


# Searching  and counting elements in a List

# A. count() Counts how many times a particular value appears.
numbers = [10, 20, 30, 20, 40]
print(numbers.count(20))  # Output: 2

# B. index() Returns the index of the first occurrence of a specified value.
numbers = [10, 20, 30, 20, 40]
print(numbers.index(20))  # Output: 1

# copying a list
a = [10, 20, 30]

b = a

b.append(40)

print(a) # Output: [10, 20, 30, 40]  # Both variables refer to the same list.
print(b) # Output: [10, 20, 30, 40]

# To create a copy of a list, you can use the copy() method or slicing
a = [10, 20, 30]
b = a.copy()  # Using copy() method
b.append(40)

print(a) # Output: [10, 20, 30]  # a remains unchanged
print(b) # Output: [10, 20, 30, 40]  # b is a separate copy of the list.


#  Other useful list operations
a = [10, 20]
b = [30, 40]

print(a + b)  # Output: [10, 20, 30, 40]  
print(a * 2)  # Output: [10, 20, 10, 20]
print(20 in a)  # Output: True
print(50 not in a)  # Output: True


# Real-world Data Science example
# Cleaning sales data - Suppose a company has recorded daily sales, but two values are invalid.

sales = [1200, -500, 1500, 1800, -200, 2100]

clean_sales = []

for sale in sales:
    if sale >= 0:
        clean_sales.append(sale)

clean_sales.sort()  # Sort the cleaned sales data

print("Original Sales Data:",sales) # Output: Original Sales Data: [1200, -500, 1500, 1800, -200, 2100]
print("Cleaned Data:", clean_sales) # Output : Cleaned Data: [1200, 1500, 1800, 2100]
print("Average Sales:", sum(clean_sales)/len(clean_sales)) # Output: Average Sales: 1650.0

