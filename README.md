# Student CLI Management System

A simple command-line application for managing student records using Python.

This project demonstrates:

- File handling
- Modular project structure
- CRUD operations
- Input validation
- Basic search functionality

---

# Features

- Add students
- View all students
- Update student information
- Delete students
- Search students by name
- Persistent storage using a text file

---

# Project Structure

```txt
student_cli/
│
├── main.py
├── storage.py
├── services.py
├── ui.py
├── utils.py
├── students.txt
└── README.md
```

---

# Requirements

- Python 3.10+

Check your Python version:

```bash
python --version
```

---

# Installation

Clone or download the project.

```bash
git clone <repository-url>
```

Or simply place all files in the same folder.

---

# Running the Program

Run the application using:

```bash
python main.py
```

---

# Menu

```txt
1. Add
2. View
3. Update
4. Delete
5. Search
6. Exit
```

---

# Example Usage

## Add Student

```txt
Choice: 1
Name: John Doe
Age: 20
Grade: A
```

## View Students

```txt
1. John Doe (20) - A
2. Jane Smith (19) - B
```

## Search Students

```txt
Search: john
1. John Doe
```

---

# Data Storage

Student data is stored in:

```txt
students.txt
```

Each record uses the format:

```txt
name|age|grade
```

Example:

```txt
John Doe|20|A
Jane Smith|19|B
```

---

# Modules Overview

## main.py

Application entry point and menu loop.

## storage.py

Handles:

- Loading students
- Saving students
- Parsing student records

## services.py

Contains business logic:

- Add
- Update
- Delete
- Search

## ui.py

Handles user interaction and menus.

## utils.py

Reusable helper functions and validation.

---

# Future Improvements

Possible upgrades:

- Use classes (`Student`)
- Add validation rules
- Store data in JSON
- Use SQLite database
- Add sorting
- Add pagination
- Export to CSV
- Build a GUI version
- Convert into a web app

---

# Learning Goals

This project is useful for learning:

- Python functions
- Modular programming
- File I/O
- Separation of concerns
- CLI application structure

---

# License

This project is open source and available under the MIT License.