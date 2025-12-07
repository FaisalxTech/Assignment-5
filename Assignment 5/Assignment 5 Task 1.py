# Task 1: Dictionary of student marks

# 1. Create a dictionary with student names as keys and marks as values
student_marks = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78,
    "David": 88
}

# 2. Ask the user to input a student's name
name = input("Enter the student's name: ")

# 3 & 4. Retrieve and display marks, or show a message if not found
if name in student_marks:
    print(f"{name}'s marks are: {student_marks[name]}")
else:
    print("Student not found in the record.")
