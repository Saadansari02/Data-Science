# This project combines loops, user input, arithmetic operators and conditional statements.

n = int(input("Enter number of students: "))
total = 0
passed = 0
failed = 0

for i in range(1, n + 1):
    marks = int(input(f"Enter student {i} marks: "))
    total += marks

    if marks >= 40:
        passed += 1
    else:
        failed += 1

if n > 0:
    average = total / n

    print("Total marks:", total)
    print("Average marks:", average)
    print("Passed students:", passed)
    print("Failed students:", failed)
else:
    print("Enter a positive number of students")