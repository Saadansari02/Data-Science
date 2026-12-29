# Create a program that accepts a student's name and marks and calculates their grade.

name = input("Enter the student's name: ")
marks = float(input("Enter the student's marks (out of 100): "))

if marks < 0 or marks > 100:
    print("Invalid marks. Please enter a value between 0 and 100.")
elif marks >= 90:
    grade = 'A+'
elif marks >= 80:
    grade = 'A'
elif marks >= 70:
    grade = 'B'
elif marks >= 60:
    grade = 'C'
elif marks >= 50:
    grade = 'D'
else:
    grade = 'F'

print(f" Student Name: {name}")
print(f" Marks: {marks}")
print(f" Grade: {grade}")