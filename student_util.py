# =========================
# Student Utility Functions
# =========================

def calculate_average(marks):
    """
    Calculate the average marks of a student.

    Args:
        marks (list): List of numeric marks.

    Returns:
        float: Average score.
    """
    if len(marks) == 0:
        return 0
    return sum(marks) / len(marks)

def get_grade(avg):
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
    
def generate_report(name, marks):
    """
    Generate formatted student report.

    Args:
        name (str): Student name.
        marks (list): List of student marks.

    Returns:
        str: Formatted report string.
    """

    # Store calculated average once
    average = calculate_average(marks)

    # Determine grade using average
    grade = get_grade(average)

    # Return formatted report
    return (
    f"Student Report\n"
    f"----------------\n"
    f"Name: {name}\n"
    f"Marks: {marks}\n"
    f"Average: {average:.2f}\n"
    f"Grade: {grade}"
)