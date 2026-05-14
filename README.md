# Student Report System

A structured beginner Python project demonstrating:

- functions
- modules/imports
- lists and dictionaries
- iteration and filtering
- file handling
- reusable utility functions
- project organization

---

# Project Structure

```text
python-refresher/
│
├── main.py
├── student_util.py
├── students.txt
├── reports.txt
├── README.md
└── .gitignore
```

---

# Features

- Load student data from file
- Calculate average marks
- Determine grades
- Generate student reports
- Filter passed students
- Find top-performing student
- Save reports to output file

---

# Input File Format

`students.txt`

```text
Laksh,85,90,78
Anmol,95,92,98
Devesh,86,91,76
```

Format:

```text
name,mark1,mark2,mark3
```

---

# Run Project

```bash
python main.py
```

---

# Example Output

```text
Student Report
----------------
Name: Laksh
Marks: 85, 90, 78
Average: 84.33
Grade: B
```

---

# Concepts Practiced

- Function decomposition
- Data parsing
- Nested data structures
- File reading/writing
- Iteration
- Filtering
- Aggregation
- Modular Python design
- Basic Git workflow

---

# Future Improvements

- Convert student dictionaries into classes
- Add exception handling
- Support CSV files
- Add unit tests