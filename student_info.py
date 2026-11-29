import streamlit as st
from database import add_student

def show_student_info():

    st.title("Student Information")

    with st.form("student_form"):

        name = st.text_input("Student Name")

        semester = st.selectbox(
            "Semester",
            ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th"]
        )

        study_hours = st.number_input(
            "Daily Study Hours", 0.0, 24.0, 4.0
        )

        attendance = st.number_input(
            "Attendance (%)", 0.0, 100.0, 85.0
        )

        previous_marks = st.number_input(
            "Previous Marks (%)", 0.0, 100.0, 75.0
        )

        assignment_marks = st.number_input(
            "Assignment Marks (%)", 0.0, 100.0, 80.0
        )

        sleep_hours = st.number_input(
            "Sleep Hours", 0.0, 24.0, 7.0
        )

        submit = st.form_submit_button("Save Student")

        if submit:

            if not name.strip():
                st.error("Please enter student name.")

            else:

                data = (
                    name,
                    semester,
                    study_hours,
                    attendance,
                    previous_marks,
                    assignment_marks,
                    sleep_hours
                )

                add_student(data)

                st.success("Student information saved successfully!")