import streamlit as st

def show_prediction():

    st.title("Student Performance Prediction")

    st.write("Enter student information below.")

    study_hours = st.slider(
        "Daily Study Hours", 0, 12, 4
    )

    attendance = st.slider(
        "Attendance (%)", 0, 100, 80
    )

    previous_marks = st.slider(
        "Previous Marks (%)", 0, 100, 70
    )

    assignment_marks = st.slider(
        "Assignment Marks (%)", 0, 100, 75
    )

    if st.button("Predict Performance"):

        prediction = (
            previous_marks * 0.4
            + assignment_marks * 0.3
            + attendance * 0.2
            + min(study_hours / 8, 1) * 100 * 0.1
        )

        prediction = round(prediction, 2)

        st.subheader("Prediction Result")

        st.metric("Predicted Score", str(prediction) + "%")

        if prediction >= 80:
            st.success("Excellent Performance")

        elif prediction >= 60:
            st.info("Good Performance")

        else:
            st.warning("Needs Improvement")

        st.caption(
            "This is a simulated prediction, not a trained ML model."
        )