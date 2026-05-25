from utils import (
    prompt_text,
    prompt_int,
    is_valid_index
)

from services import (
    add_student,
    update_student,
    delete_student,
    search_students
)


def menu():
    print("""
1. Add
2. View
3. Update
4. Delete
5. Search
6. Exit
""")


def handle_add(students):
    name = prompt_text("Name: ")
    age = prompt_int("Age: ")
    grade = prompt_text("Grade: ")

    print(add_student(
        students,
        name,
        age,
        grade
    ))


def handle_view(students):
    if not students:
        print("\nNo students available.")
        return

    for i, s in enumerate(students, 1):
        print(
            f"{i}. "
            f"{s['name']} "
            f"({s['age']}) - "
            f"{s['grade']}"
        )


def handle_update(students):
    i = prompt_int("Student number: ")

    if not is_valid_index(students, i):
        print("Invalid.")
        return

    field = input(
        "Field (name/age/grade): "
    ).strip()

    value = prompt_text("New value: ")

    if field == "age":
        value = int(value)

    print(update_student(
        students,
        i,
        field,
        value
    ))


def handle_delete(students):
    i = prompt_int("Student number: ")

    if not is_valid_index(students, i):
        print("Invalid.")
        return

    print(delete_student(students, i))


def handle_search(students):
    keyword = prompt_text("Search: ")

    results = search_students(
        students,
        keyword
    )

    if not results:
        print("No results.")
        return

    for i, s in enumerate(results, 1):
        print(f"{i}. {s['name']}")