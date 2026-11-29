import streamlit as st

def show_dashboard():

    st.title("Study Habit Analysis")
    st.title("Anlayze your daily study habits")

study_hours = st.number_input("Daily Study Hours", 0, 24, 5)
sleep_hours = st.number_input("Daily Sleep Hours", 0, 24, 8)
revision_hours = st.number_input("Daily Revision Hours", 0, 12, 2)
break_hours = st.number_input("Daily Break Hours", 0, 12, 2)

if st.button("Analyze Study Habits"):
    st.write("Study Hours:", study_hours)
    st.write("Sleep Hours:", sleep_hours)
    st.write("Revision Hours:", revision_hours)
    st.write("Break Hours:", break_hours)