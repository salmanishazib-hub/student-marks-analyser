import numpy as np

# Student data
students = ["Aarav", "Priya", "Rohan", "Sneha", "Vikram",
            "Neha", "Arjun", "Pooja", "Rahul", "Divya"]

marks = np.array([72, 85, 60, 90, 55, 78, 88, 45, 95, 67])

# Analysis using NumPy
print("=" * 35)
print("   STUDENT MARKS ANALYSER")
print("=" * 35)
print(f"Average marks   : {np.mean(marks):.1f}")
print(f"Median marks    : {np.median(marks):.1f}")
print(f"Highest marks   : {np.max(marks)}")
print(f"Lowest marks    : {np.min(marks)}")
print(f"Students passed : {np.sum(marks >= 40)}")
print(f"Students failed : {np.sum(marks < 40)}")
print(f"Topper          : {students[np.argmax(marks)]}")
print("=" * 35)

# Grade wise distribution
print("\nGrade Distribution:")
for name, mark in zip(students, marks):
    if mark >= 90:
        grade = "A+"
    elif mark >= 75:
        grade = "A"
    elif mark >= 60:
        grade = "B"
    elif mark >= 40:
        grade = "C"
    else:
        grade = "F"
    print(f"  {name:<10} {mark}  →  {grade}")
