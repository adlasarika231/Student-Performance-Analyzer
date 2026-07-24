import numpy as np

# --------------------------------------------------
# Student Performance Analyzer
# --------------------------------------------------

print("=" * 50)
print("      STUDENT PERFORMANCE ANALYZER")
print("=" * 50)

# --------------------------------------------------
# Number of Students
# --------------------------------------------------

num_students = int(input("Enter the number of students: "))

students = []
marks = []

# --------------------------------------------------
# 1. Student Details (Input)
# --------------------------------------------------

print("\nEnter Student Details")

for i in range(num_students):
    print(f"\nStudent {i+1}")

    name = input("Enter Name: ")
    students.append(name)

    mark = int(input("Enter Marks (0-100): "))
    marks.append(mark)

# Convert list to NumPy array
marks = np.array(marks)

# --------------------------------------------------
# 1. Student Details (Display)
# --------------------------------------------------

print("\n" + "=" * 50)
print("1. STUDENT DETAILS")
print("=" * 50)

print(f"{'Name':<20}{'Marks'}")
print("-" * 30)

for name, mark in zip(students, marks):
    print(f"{name:<20}{mark}")

# --------------------------------------------------
# 2. Class Statistics
# --------------------------------------------------

average = np.mean(marks)
highest = np.max(marks)
lowest = np.min(marks)
median = np.median(marks)
std = np.std(marks)

print("\n" + "=" * 50)
print("2. CLASS STATISTICS")
print("=" * 50)

print(f"Average Marks      : {average:.2f}")
print(f"Highest Marks      : {highest}")
print(f"Lowest Marks       : {lowest}")
print(f"Median Marks       : {median}")
print(f"Standard Deviation : {std:.2f}")

# --------------------------------------------------
# 3. Class Topper
# --------------------------------------------------

top_index = np.argmax(marks)

print("\n" + "=" * 50)
print("3. CLASS TOPPER")
print("=" * 50)

print(f"Name  : {students[top_index]}")
print(f"Marks : {marks[top_index]}")

# --------------------------------------------------
# 4. Top 3 Students
# --------------------------------------------------

print("\n" + "=" * 50)
print("4. TOP 3 STUDENTS")
print("=" * 50)

sorted_indices = np.argsort(marks)[::-1]

top_students = min(3, num_students)

for i in range(top_students):
    index = sorted_indices[i]
    print(f"{i+1}. {students[index]:<20}{marks[index]}")

# --------------------------------------------------
# 5. Students Above Average
# --------------------------------------------------

print("\n" + "=" * 50)
print("5. STUDENTS ABOVE AVERAGE")
print("=" * 50)

for name, mark in zip(students, marks):
    if mark > average:
        print(f"{name:<20}{mark}")

# --------------------------------------------------
# 6. Students Below Average
# --------------------------------------------------

print("\n" + "=" * 50)
print("6. STUDENTS BELOW AVERAGE")
print("=" * 50)

for name, mark in zip(students, marks):
    if mark < average:
        print(f"{name:<20}{mark}")

# --------------------------------------------------
# 7. Student Grades
# --------------------------------------------------

print("\n" + "=" * 50)
print("7. STUDENT GRADES")
print("=" * 50)

grade_count = {
    "A": 0,
    "B": 0,
    "C": 0,
    "D": 0,
    "F": 0
}

for name, mark in zip(students, marks):

    if mark >= 90:
        grade = "A"
    elif mark >= 75:
        grade = "B"
    elif mark >= 60:
        grade = "C"
    elif mark >= 40:
        grade = "D"
    else:
        grade = "F"

    grade_count[grade] += 1

    print(f"{name:<20}{mark:<5} Grade : {grade}")

# --------------------------------------------------
# 8. Grade Summary
# --------------------------------------------------

print("\n" + "=" * 50)
print("8. GRADE SUMMARY")
print("=" * 50)

for grade, count in grade_count.items():
    print(f"{grade} Grade : {count} Student(s)")

# --------------------------------------------------
# 9. Final Report
# --------------------------------------------------

print("\n" + "=" * 50)
print("9. FINAL REPORT")
print("=" * 50)

print(f"Total Students        : {num_students}")
print(f"Average Marks         : {average:.2f}")
print(f"Highest Marks         : {highest}")
print(f"Lowest Marks          : {lowest}")
print(f"Median Marks          : {median}")
print(f"Standard Deviation    : {std:.2f}")
print(f"Class Topper          : {students[top_index]}")
print(f"Topper Marks          : {marks[top_index]}")

print("\nGrade Distribution")

for grade, count in grade_count.items():
    print(f"{grade} : {count}")

print("\nProgram Finished Successfully!")