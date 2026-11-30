def calculate_average(grades):
    return sum(grades) / len(grades)


def find_best_student(students):
    best_name = ""
    best_average = 0

    for name, grades in students.items():
        avg = calculate_average(grades)

        if avg > best_average:
            best_average = avg
            best_name = name

    return best_name, best_average


students = {
    "Ali": [18, 20, 19],
    "Sara": [20, 20, 19],
    "Reza": [15, 17, 16]
}

best_student, average = find_best_student(students)

print(f"Best Student: {best_student}")
print(f"Average: {average:.2f}")