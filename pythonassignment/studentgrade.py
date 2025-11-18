'''
2 Student Grades
Create a dictionary where the keys are student names and the values are their grades. Allow the user to:
Add a new student and grade.
Update an existing student’s grade.
Print all student grades.
Used dictionary and basic operations. Using if else:
'''

student_grades = {}
def add_student(name, grade):
    student_grades[name] = grade

def update_student(name, grade):
    if name in student_grades:
        student_grades[name] = grade
    else:
        print(f"Student {name} not found.")

def print_grades():
    for name, grade in student_grades.items():
        print(f"{name}: {grade}")

while True:
    action = input("Choose an action: add, update, print, or quit: ").strip().lower()
    if action == "add":
        name = input("Enter student name: ")
        grade = input("Enter student grade: ")
        add_student(name, grade)
    elif action == "update":
        name = input("Enter student name: ")
        grade = input("Enter new grade: ")
        update_student(name, grade)
    elif action == "print":
        print_grades()
    elif action == "quit":
        break
    else:
        print("Invalid action. Please try again.")

