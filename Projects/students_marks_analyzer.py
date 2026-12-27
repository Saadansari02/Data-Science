name = input("Enter student name: ")

maths = float(input("Enter marks in Maths: "))
python = float(input("Enter marks in python: "))
statistics = float(input("Enter marks in Statistics: "))

total = maths + python + statistics
average = total / 3

passed = maths >= 35 and python >= 35 and statistics >= 35

print("\n--- STUDENT REPORT ---")
print(f"Name: {name}")
print(f"Total Marks: {total}/300")
print(f"Average Marks: {average:.2f}%")
print(f"Passed: {passed}")