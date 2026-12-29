# input() function

name = input("Enter your name: ")
print("Welcome", name)

#  Accepting numerical input

a = input("Enter a number: ")
b = input("Enter another number: ")
print(a+b)


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(a + b)

# Output formatting using f-strings

# Normal Method
name = "Saad"
age = 20

print("My name is", name, "and my age is", age)

# Using f-strings

name = "Saad"
age = 20

print(f"My name is {name} and my age is {age}")

# formating decimal numbers

average = 85.6789
print(f"Average: {average:.2f}")

# Arithematic Operators

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)

# comparison Operators

marks = 75

print(marks > 50)
print(marks < 50)
print(marks >= 50)
print(marks <= 50)
print(marks == 50)
print(marks != 50)

# Logical Operators

age = 20
marks = 75

print(age > 18 and marks > 50)
print(age > 18 or marks > 50)
print(not age > 18)

# Assignment Operators

x = 10
x += 5

print(x)