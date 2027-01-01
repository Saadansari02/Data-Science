# Assignment

# Create a list of five numbers. Use append(), insert() and extend().
numbers = [1, 2, 3, 4, 5]
numbers.append(6)  # Append 6 to the end of the list
numbers.insert(2, 2.5)  # Insert 2.5 at index 2
numbers.extend([7, 8, 9])  # Extend the list with another list
print(numbers)  # Output: [1, 2, 2.5, 3, 4, 5, 6, 7, 8, 9]

# Create a list and demonstrate remove(), pop() and clear().
numbers = [10, 20, 30, 40, 50]
numbers.remove(30) # Remove the first occurrence of 30
numbers.pop(1)  # Remove the element at index 1 (20)
numbers.clear()  # Clear all elements from the list
print(numbers)  # Output: []

# Sort a list of student marks in ascending and descending order.
marks = [85, 92, 78, 90]
marks.sort()  # Sort in ascending order
print(marks)  # Output: [78, 85, 90, 92]
marks.sort(reverse=True)  # Sort in descending order
print(marks)  # Output: [92, 90, 85, 78]

# Remove duplicate values from [10, 20, 10, 30, 20, 40] using a loop, append() and the in operator.
numbers = [10, 20, 10, 30, 20, 40]
unique_numbers = []
for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)
print(unique_numbers)  # Output: [10, 20, 30, 40]

# Accept five numbers from the user using a loop and append(). Display the sorted list, maximum, minimum and average.
numbers = []
for _ in range(5):
    num = float(input("Enter a number: "))
    numbers.append(num)

numbers.sort()
print("Sorted list:", numbers)
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Average:", sum(numbers) / len(numbers))

