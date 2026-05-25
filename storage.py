from pathlib import Path

STUDENTS_FILE = Path("students.txt")


def parse_student(line):
    if not line:
        return None

    parts = line.split("|")

    if len(parts) != 3:
        return None

    try:
        return {
            "name": parts[0],
            "age": int(parts[1]),
            "grade": parts[2]
        }
    except ValueError:
        return None


def load_students():
    if not STUDENTS_FILE.exists():
        return []

    students = []

    with STUDENTS_FILE.open("r") as file:
        for line in file:
            s = parse_student(line.strip())

            if s:
                students.append(s)

    return students


def save_students(students):
    with STUDENTS_FILE.open("w") as file:
        for s in students:
            file.write(
                f"{s['name']}|{s['age']}|{s['grade']}\n"
            )