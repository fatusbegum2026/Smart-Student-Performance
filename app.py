import streamlit as st

from database import create_tables
from auth import signup_user, login_user

from student_info import show_student_info
from dashboard import show_dashboard
from performance_dashboard import show_performance_dashboard
from prediction import show_prediction


st.set_page_config(
    page_title="Smart Student System",
    layout="wide"
)

create_tables()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    st.title("Smart Student Study Habit System")

    option = st.radio(
        "Select Option",
        ["Login", "Signup"],
        horizontal=True
    )

    if option == "Signup":

        st.subheader("Create New Account")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Signup"):

            if signup_user(username, password):
                st.success("Account created. Please login.")

            else:
                st.error(
                    "Username already exists or password is too short. Use at least 8 characters."
                )

    else:

        st.subheader("User Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            if login_user(username, password):

                st.session_state.logged_in = True
                st.session_state.username = username

                st.rerun()

            else:
                st.error("Invalid username or password.")

else:

    st.sidebar.title("Smart Student System")

    st.sidebar.write(
        "Welcome " + st.session_state.username
    )

    page = st.sidebar.radio(
        "Navigation",
        [
            "Home",
            "Student Information",
            "Study Habits",
            "Performance Dashboard",
            "Prediction"
        ]
    )

    if st.sidebar.button("Logout"):

        st.session_state.logged_in = False
        st.session_state.username = ""

        st.rerun()

    if page == "Home":

        st.title("Smart Student Dashboard")

        st.write(
            "Welcome to Smart Student Study Habit "
            "and Performance Prediction System."
        )

        st.info(
            "Analyze study habits and understand "
            "student academic performance."
        )

    elif page == "Student Information":

        show_student_info()

    elif page == "Study Habits":

        show_dashboard()

    elif page == "Performance Dashboard":

        show_performance_dashboard()

    elif page == "Prediction":

        show_prediction()
   