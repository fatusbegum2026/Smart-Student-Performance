import streamlit as st
import pandas as pd

from database import get_students

def show_performance_dashboard():

    st.title("Student Performance Dashboard")

    records = get_students()

    if not records:

        st.info("No student records available. Please add student information first.")

        return

    columns = [
        "ID",
        "Name",
        "Semester",
        "Study Hours",
        "Attendance",
        "Previous Marks",
        "Assignment Marks",
        "Sleep Hours"
    ]

    df = pd.DataFrame(records, columns=columns)

    average_marks = df["Previous Marks"].mean()
    average_attendance = df["Attendance"].mean()
    average_study = df["Study Hours"].mean()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Students", len(df))
    col2.metric("Average Marks", f"{average_marks:.1f}%")
    col3.metric("Average Attendance", f"{average_attendance:.1f}%")

    st.subheader("Student Records")

    st.dataframe(df)

    st.subheader("Student Marks Chart")

    st.bar_chart(
        df.set_index("Name")["Previous Marks"]
    )

    st.subheader("Study Hours Chart")

    st.bar_chart(
        df.set_index("Name")["Study Hours"]
    )