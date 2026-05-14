# =========================
# Student Utility Functions
# =========================

def load_students(filename: str) -> list:
    students = []

    with open(filename, "r") as file:
        lines = file.readlines()
    
        for line in lines:
            line = line.strip()
    
            parts = line.split(",")
    
            name = parts[0]
    
            marks = list(map(int, parts[1:]))
    
            student = {
                "name": name,
                "marks": marks
            }
    
            students.append(student)
    
    return students


def calculate_average(marks: list) -> float:
    """
    Calculate the average marks of a student.

    Args:
        marks (list): List of numeric marks.

    Returns:
        float: Average score.
    """

    if not marks:
        return 0
    
    return sum(marks) / len(marks)


def get_grade(avg: float) -> str:
    """
    Determine grade from average marks.

    Grade Rules:
        A -> 90 and above
        B -> 75 to 89
        C -> 60 to 74
        D -> Below 60

    Args:
        avg (float): Student average marks.

    Returns:
        str: Grade letter.
    """

    if avg >= 90:
        return 'A'

    elif avg >= 75:
        return 'B'

    elif avg >= 60:
        return 'C'

    else:
        return 'D'
    

def generate_report(student: dict) -> str:
    """
    Generate formatted student report.

    Args:
        student (dict): Student dictionary.

    Returns:
        str: Formatted report string.
    """

    average = calculate_average(student['marks'])

    grade = get_grade(average)

    marks_str = ", ".join(map(str, student["marks"]))

    return (
        f"Student Report\n"
        f"----------------\n"
        f"Name: {student['name']}\n"
        f"Marks: {marks_str}\n"
        f"Average: {average:.2f}\n"
        f"Grade: {grade}"
    )

def get_passed_students(students: list) -> list:

    passed_students = []

    for student in students:

        average = calculate_average(student['marks'])

        if average >= 60:
            passed_students.append(student)

    return passed_students

def find_top_student(students: list) -> list:

    topper = None

    topper_score = float("-inf")

    for student in students:

        average = calculate_average(student['marks'])

        if average > topper_score:

            topper = student

            topper_score = average

    return topper

def save_reports(filename: str, reports: list) -> None:

    with open(filename, "w") as file:

        for report in reports:

            file.write(report)

            file.write("\n\n")