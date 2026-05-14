# Student Result Manager

A command-line application to manage and analyse student results. Built as the Lecture 6 project for CS50P.

## Description

Student Result Manager is a CSV-based result management system that allows teachers to add student results, view and filter them, search by name, and generate a class summary — all from a simple numbered menu. Every result is automatically timestamped with the date it was entered.

## Features

- Add student results with automatic grade calculation and date stamping
- View all stored results in a clean formatted layout
- Filter results by grade (A+, A, B, C, F)
- Search results by student name
- Class summary showing total students, class average, highest scorer, and lowest scorer

## How to Run

```
python project.py
```

No external libraries required. Uses only Python standard library modules.

## Usage

When you run the program, you will see this menu:

```
1. Add student result
2. View all results
3. View results by grade
4. Search by student name
5. Class summary
6. Exit
```

Enter the number of the command you want to run.

### Adding a Result

Enter the student name, subject, and marks out of 100. The program automatically calculates the grade and records today's date.

### Grade Scale

| Marks     | Grade |
|-----------|-------|
| 90 - 100  | A+    |
| 80 - 89   | A     |
| 70 - 79   | B     |
| 60 - 69   | C     |
| Below 60  | F     |

## Data Storage

All results are saved to `results.csv` in the same directory. The file is created automatically on first use. The CSV contains these columns: name, subject, marks, grade, date.

## Concepts Used

- File I/O with `open()` and `with` (Lecture 6)
- CSV reading and writing with `csv.DictReader` and `csv.DictWriter` (Lecture 6)
- Automatic date capture with `datetime` (Lecture 6)
- Exception handling for invalid marks input (Lecture 3)
- Loops and conditionals for the menu system (Lectures 1 and 2)
- Functions (Lecture 0)

## Author

CS50P Student — Lecture 6 Project
