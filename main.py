from student_util import generate_report

def main():
    student_name = "Laksh"
    student_marks = [85, 90, 78]

    report = generate_report(student_name, student_marks)

    print(report)

if __name__ == "__main__":
    main()