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

# Assignments

# 1. Accept name, age and college from the user. Display using an f-string.
name = input("Enter your name: ")
age = int(input("Enter your age: "))
college = input("Enter your college name: ")

print(f"Name: {name}")
print(f"Age: {age}")
print(f"College: {college}")

# 2. Accept two numbers and perform all seven arithmetic operations. Use a nonzero second number.

a = int(input("Enter first number: "))
b = int(input("Enter second number (non-zero): "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)

# 3. Accept temperature in Celsius and convert it to Fahrenheit.

celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"Temperature in Fahrenheit: {fahrenheit}")

# 4. Accept age and display whether the person is eligible to vote based on age (18 or above), using a comparison operator.

age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")


# 5. Accept product price, quantity and discount percentage. Calculate the final shopping bill.

price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))
discount = float(input("Enter discount percentage: "))

total_price = price * quantity
discount_amount = total_price * (discount / 100)
final_bill = total_price - discount_amount
print(f"Final shopping bill: {final_bill}")
