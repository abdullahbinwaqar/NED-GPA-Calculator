from tkinter import messagebox
class Subject:
    def __init__(self, coursename, credit, marks, grade, gpa):
        self.CourseName = coursename
        self.CreditHours = credit
        self.Marks = marks
        self.Grade = grade
        self.SubjGPA = gpa


N = int(input("Enter Number Of Subjects: "))
Subjects = []

for i in range(N):
    CourseName = input(f"Course Name {i+1}: ")
    while True:
        try:
            Marks = int(input(f"Marks {i+1}: "))
            if 0 <=  Marks <= 100:
                break
            else:
                print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input! Enter numeric value.")

    while True:
        try:
            CreditHours = int(input(f"Credit Hour {i+1}: "))
            if CreditHours >=2 and CreditHours <= 4:
                break
            else:
                print("Credit Hours must be between 2 and 4.")
        except ValueError:
            print("Invalid input! Enter numeric value.")

    if Marks >= 94:
        Grade = "A+"
        GPA = 4.00
    elif Marks >= 85:
        Grade = "A"
        GPA = 4.00
    elif Marks >= 80:
        Grade = "A-"
        GPA = 3.70
    elif Marks >= 75:
        Grade = "B+"
        GPA = 3.40
    elif Marks >= 70:
        Grade = "B"
        GPA = 3.00
    elif Marks >= 67:
        Grade = "B-"
        GPA = 2.70
    elif Marks >= 64:
        Grade = "C+"
        GPA = 2.40
    elif Marks >= 60:
        Grade = "C"
        GPA = 2.00
    elif Marks >= 57:
        Grade = "C-"
        GPA = 1.70
    elif Marks >= 50:
        Grade = "D"
        GPA = 1.00
    else:
        Grade = "F"
        GPA = 0.00

    Subjects.append(Subject(CourseName, CreditHours, Marks, Grade, GPA))

TotalCH = 0
TotalGPA = 0.00

for subject in Subjects:
    TotalCH += subject.CreditHours
    TotalGPA += subject.SubjGPA * subject.CreditHours

if TotalCH == 0:
    print("No subjects entered. Cannot calculate GPA.")
else:
    SemesterGPA = TotalGPA / TotalCH
    print(f"Semester GPA is: {SemesterGPA:.2f}")