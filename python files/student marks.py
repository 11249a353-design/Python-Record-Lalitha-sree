# student_marks.py
marks = float(input("Enter student's marks (0-100): "))

if marks < 0 or marks > 100:
    print("Invalid marks")
else:
    if marks >= 75:
        grade = "A"
    elif marks >= 60:
        grade = "B"
    elif marks >= 45:
        grade = "C"
    elif marks >= 35:
        grade = "D"
    else:
        grade = "F"
    status = "Pass" if marks >= 35 else "Fail"
    print(f"Marks: {marks}, Status: {status}, Grade: {grade}")
