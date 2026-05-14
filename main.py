from student_util import (
    load_students,
    generate_report, 
    get_passed_students, 
    find_top_student,
    save_reports
)

def main():

    students = load_students("students.txt")

    # Generate and save student reports
    reports = []

    for student in students:

        report = generate_report(student)

        reports.append(report)

        print(report)
        print()

    save_reports("reports.txt", reports)

    # Analyze student performance
    passed_students = get_passed_students(students)

    print("\nPassed Students:")

    for student in passed_students:
        print(student["name"])

    top_student = find_top_student(students)

    if top_student:

        print("\nTop Student:")

        print(top_student["name"])

if __name__ == "__main__":
    main()