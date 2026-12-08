# Christopher Monarrez M13P1

# Variables

# Grades Var 0
grades = 0 

# Total Students Var 0
all_students = 0

# Dictionary of Students
students = {"John": 90, "Patrick": 80, "Dave": 70, "Trisha": 60, "Lorna": 50}

# Prints Heading
print("Student Name", "Grade".rjust(10))

for name in students:
    print(name, students[name])

    grades = (grades + students[name])
    all_students = (all_students + 1)

# Average Calc
average = (grades / all_students)

# Display
print("Class Average: ", average)

