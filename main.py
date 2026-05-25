from storage import load_students
from ui import (
    menu,
    handle_add,
    handle_view,
    handle_update,
    handle_delete,
    handle_search
)


def main():
    students = load_students()

    actions = {
        "1": handle_add,
        "2": handle_view,
        "3": handle_update,
        "4": handle_delete,
        "5": handle_search
    }

    while True:
        menu()

        choice = input("Choice: ")

        if choice == "6":
            print("Goodbye!")
            break

        action = actions.get(choice)

        if action:
            action(students)
        else:
            print("Invalid.")


if __name__ == "__main__":
    main()