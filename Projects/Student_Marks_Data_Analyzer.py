# Student Marks Data Analyzer

marks = [85, 32, 78, 90, 28, 65, 40, 95]

print("----- Student Marks Data Analyzer -----")
print("Total Students:", len(marks))
print("Total Marks:", sum(marks))
print("Average Marks:", sum(marks)/len(marks))
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))
print("Passed Students:", len([mark for mark in marks if mark >= 40]))
print("Failed Students:", len([mark for mark in marks if mark < 40]))
print("Pass Percentage:", len([mark for mark in marks if mark >= 40]) / len(marks) * 100)