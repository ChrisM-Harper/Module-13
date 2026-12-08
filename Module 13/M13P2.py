# Christopher Monarrez M13P2

# Variables

# Grades Dictionary
grades = {"John": [90, 85, 80], "Patrick": [80, 75, 70], "Dave": [70, 65, 60], "Trisha": [60, 55, 50], "Lorna": [50, 45, 40]}

# defining Studnt Grade Function
def student_grade_calc(grades):
    student_averages = []
    exam_1_total = 0
    exam_2_total = 0
    exam_3_total = 0

    for name in grades:
        exam_1_total += grades[name][0]
        exam_2_total += grades[name][1]
        exam_3_total += grades[name][2]

        avg = sum(grades[name]) / 3
        student_averages.append([name, avg])

    class_avg_1 = exam_1_total / len(grades)
    class_avg_2 = exam_2_total / len(grades)
    class_avg_3 = exam_3_total / len(grades)

    return student_averages, class_avg_1, class_avg_2, class_avg_3


# Calculations
student_averages, class_avg_1, class_avg_2, class_avg_3 = student_grade_calc(grades)


# Display
print()
print("Student Grade Averages")
print()
print("Class Exam Averages")
print()
for student in student_averages:
    print(student[0], student[1])

print()
print("Exam 1: ", round(class_avg_1, 2))
print("Exam 2: ", round(class_avg_2, 2))
print("Exam 3: ", round(class_avg_3, 2))