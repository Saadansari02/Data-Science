student_count = int(input("Enter number of students: "))

if student_count <= 0:
    print("Number of students must be positive.")
else:
    total_marks = 0
    highest_marks = -1
    lowest_marks = 101
    highest_student = ""
    passed_count = 0
    failed_count = 0

    for student_number in range(1, student_count + 1):
        name = input("Enter student name: ")
        marks = float(input("Enter marks: "))

        while marks < 0 or marks > 100:
                print("Invalid marks! Enter marks between 0 and 100.")
                marks = float(input("Enter marks: "))

        if marks >= 90:
            grade = "A+"
        elif marks >= 80:
            grade = "A"
        elif marks >= 70:
            grade = "B"
        elif marks >= 60:
            grade = "C"
        elif marks >= 40:
            grade = "D"
        else:
            grade = "F"

        print(f"Grade: {grade}")

        total_marks += marks

        if marks > highest_marks:
            highest_marks = marks
            highest_student = name
        if marks < lowest_marks:
            lowest_marks = marks

        if marks >= 40:
            passed_count += 1
        else:
            failed_count += 1

    class_average = total_marks / student_count
    pass_percentage = (passed_count / student_count) * 100

    print("\n----- CLASS PERFORMANCE REPORT -----")
    print("Total students:", student_count)
    print("Total marks:", f"{total_marks:g}")
    print("Average marks:", f"{class_average:.2f}")
    print("Highest marks:", f"{highest_marks:g}")
    print("Lowest marks:", f"{lowest_marks:g}")
    print("Topper:", highest_student)
    print("Passed students:", passed_count)
    print("Failed students:", failed_count)
    print("Pass percentage:", f"{pass_percentage:.2f}%")