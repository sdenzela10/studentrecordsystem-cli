from storage import save_students


def add_student(students, name, age, grade):
    students.append({
        "name": name,
        "age": age,
        "grade": grade
    })

    save_students(students)

    return "Student added."


def update_student(students, i, field, value):
    students[i - 1][field] = value

    save_students(students)

    return "Updated."


def delete_student(students, i):
    students.pop(i - 1)

    save_students(students)

    return "Deleted."


def search_students(students, keyword):
    keyword = keyword.lower()

    return [
        s for s in students
        if keyword in s["name"].lower()
    ]