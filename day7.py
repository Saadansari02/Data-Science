# 1.Write a Python program that accepts three numbers from the user and displays the largest number.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    print("Largest number:",a)
elif b > a and b > c:
    print("Largest number:",b)
else:
    print("Largest number:",c)


# 2.Accept a number n from the user and count the total even and odd numbers between 1 and n, inclusive.
n = int(input("Enter a number: "))
count_even = 0
count_odd = 0

for number in range(1, n + 1):
    if number % 2 == 0:
        count_even += 1
    else:
        count_odd += 1

print("Even numbers:", count_even)
print("Odd numbers:", count_odd)


# 3.Accept a non-negative integer and calculate its factorial.
n = int(input("Enter a non-negative integer: "))

if n < 0:
    print("Factorial is not defined for negative numbers.")
else:
    factorial = 1
    for number in range(2, n + 1):
        factorial *= number
    print("Factorial:", factorial)


# 4. Write a program that checks whether a given integer is prime.
number = int(input("Enter a number: "))

if number < 2:
    print(number, "is not a prime number.")
else:
    is_prime = True
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            is_prime = False
            break

    if is_prime:
        print(number, "is a prime number.")
    else:
        print(number, "is not a prime number.")


# 5.Accept the number of subjects and then accept the marks for each subject using a loop. Calculate the total, average, highest and lowest marks.
subject_count = int(input("Enter the number of subjects: "))
total = 0
highest = 0
lowest = 100

for i in range(1, subject_count + 1):
    mark = float(input(f"Enter marks for subject {i}: "))
    total += mark

    if mark > highest:
        highest = mark
    if mark < lowest:
        lowest = mark

average = total / subject_count

print("Total marks:", total)
print("Average marks:", average)
print("Highest marks:", highest)
print("Lowest marks:", lowest)


# Debugging Assesment

# Question 1 – Voting eligibility
age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible")


# Question 2 – Sum of natural numbers
total = 0

for i in range(1, 10):
    total += i

print(total)


# Question 3 – While loop 
i = 1

while i <= 5:
    print(i)
    i += 1
