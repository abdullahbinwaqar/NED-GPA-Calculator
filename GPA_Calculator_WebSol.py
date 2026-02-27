import streamlit as st
import pandas as pd
from PIL import Image

st.set_page_config(page_title="NED UET GPA Calculator", page_icon="🎓")

logo = Image.open("NED-pakistan.png")  

col1, col2 = st.columns([1, 5])
with col1:
    st.image(logo, width=100)
with col2:
    st.title("NED University of Engineering and Technology")
    st.subheader("Semester GPA Calculator")

st.write("---")

class Subject:
    def __init__(self, name, credit, marks):
        self.CourseName = name
        self.CreditHours = credit
        self.Marks = marks
        self.Grade, self.SubjGPA = self.calculate_grade()

    def calculate_grade(self):
        if self.Marks >= 94:
            return "A+", 4.00
        elif self.Marks >= 85:
            return "A", 4.00
        elif self.Marks >= 80:
            return "A-", 3.70
        elif self.Marks >= 75:
            return "B+", 3.40
        elif self.Marks >= 70:
            return "B", 3.00
        elif self.Marks >= 67:
            return "B-", 2.70
        elif self.Marks >= 64:
            return "C+", 2.40
        elif self.Marks >= 60:
            return "C", 2.00
        elif self.Marks >= 57:
            return "C-", 1.70
        elif self.Marks >= 50:
            return "D", 1.00
        else:
            return "F", 0.00

N = st.number_input("Enter Number of Subjects:", min_value=1, step=1)
SubjectsList = []

st.write("---")
st.subheader("Enter Subject Details:")

for i in range(int(N)):
    st.markdown(f"### Subject {i+1}")
    name = st.text_input(f"Course Name {i+1}", key=f"name_{i}")
    marks = st.number_input(f"Marks {i+1}", min_value=0, max_value=100, step=1, key=f"marks_{i}")
    credit = st.number_input(f"Credit Hours {i+1} (2-4)", min_value=2, max_value=4, step=1, key=f"credit_{i}")
    
    if name:
        SubjectsList.append(Subject(name, credit, marks))

if st.button("Calculate GPA"):
    if not SubjectsList:
        st.warning("Please enter at least one subject.")
    else:
        TotalCH = sum(s.CreditHours for s in SubjectsList)
        TotalGPA = sum(s.SubjGPA * s.CreditHours for s in SubjectsList)
        SemesterGPA = TotalGPA / TotalCH

        st.success(f"Your Semester GPA is: {SemesterGPA:.2f}")

        # Show full table
        st.subheader("Subjects Summary")
        summary_data = {
            "Course Name": [s.CourseName for s in SubjectsList],
            "Marks": [s.Marks for s in SubjectsList],
            "Credit Hours": [s.CreditHours for s in SubjectsList],
            "Grade": [s.Grade for s in SubjectsList],
            "GPA": [s.SubjGPA for s in SubjectsList],
        }
        st.table(pd.DataFrame(summary_data))