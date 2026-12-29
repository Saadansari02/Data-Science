# Conditional Statements

# if statement
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")

# if-else statement
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")


num = int(input("Enter a number: "))
if num % 2==0:
    print(f"{num} is an even number.")
else:
    print(f"{num} is an odd number.")

# if-elif-else statement
num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")

# Nested if statement
age = int(input("Enter your age: "))
has_id = input("Do you have an ID? (yes/no): ")
if age >= 18:
    if has_id == "yes":
        print("Entry allowed.")
    else:
        print("Entry denied. ID required.")
else:
    print("Entry denied. You must be at least 18 years old.")

# Conditional statements with logical operators
marks = int(input("Enter your marks: "))
attendance = int(input("Enter your attendance percentage: "))
if marks >= 50 and attendance >= 75:
    print("You are eligible")
else:
    print("You are not eligible")