# Assignment

# 1. Create a list of five numbers and print the first, third and last elements.
numbers = [10, 20, 30, 40, 50]
print("First element:", numbers[0])  # Output: 10
print("Third element:", numbers[2])  # Output: 30
print("Last element:", numbers[-1])  # Output: 50


# 2. Create a list of ten numbers. Print the first five, last three and reversed list.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("First five elements:", numbers[:5])  # Output: [1, 2, 3, 4, 5]
print("Last three elements:", numbers[-3:])  # Output: [8, 9, 10]
print("Reversed list:", numbers[::-1])  # Output: [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]


# 3. Create a list of ten numbers and print only the even numbers using a loop.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Even numbers:")
for n in numbers:
    if n % 2 == 0:
        print(n)


# 4. Calculate the total, average, maximum and minimum of a list of marks.
marks = [85, 32, 78, 90, 28, 65, 40, 95]
print("Total Marks:", sum(marks))  # Output: 513
print("Average Marks:", sum(marks)/len(marks))  # Output: 64.125
print("Maximum Marks:", max(marks))  # Output: 95
print("Minimum Marks:", min(marks))  # Output: 28


# 5. Count the positive, negative and zero values in a list.
numbers = [10, -5, 0, 15, -3, 0, 7]
positive_count = len([n for n in numbers if n > 0]) # Output: 3
negative_count = len([n for n in numbers if n < 0]) # Output: 2
zero_count = len([n for n in numbers if n == 0]) # Output: 2