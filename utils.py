def prompt_text(msg):
    while True:
        value = input(msg).strip()

        if value:
            return value

        print("Required.")


def prompt_int(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Enter a valid number.")


def is_valid_index(students, i):
    return 1 <= i <= len(students)