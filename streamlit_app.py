import streamlit as st
import requests

st.set_page_config(
    page_title="Student Dropout Risk Prediction",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Student Dropout Risk Prediction")
st.write("Enter student details to predict the dropout class.")
# Categorical Widgets
gender = st.selectbox(
    "Select Gender",
    ["Male", "Female", "Other"]
)

age = st.number_input(
    "Age", min_value=15, max_value=30, value=21
)

nationality = st.selectbox(
    "Select Nationality",
    ["Brazil", "USA", "Canada", "Indonesia", "Philippines",
     "Egypt", "India", "China", "UK", "Mexico", "Nigeria",
     "South Korea", "Pakistan", "Germany", "Australia"]
)

first_generation = st.selectbox(
    "First Generation Student",
    [0, 1]
)

disability_status = st.selectbox(
    "Disability Status",
    [0, 1]
)

family_income_level = st.selectbox(
    "Family Income Level",
    ["Low", "Middle", "High"]
)

scholarship_holder = st.selectbox(
    "Scholarship Holder",
    [0, 1]
)

tuition_up_to_date = st.selectbox(
    "Tuition Up To Date",
    [0, 1]
)

part_time_job = st.selectbox(
    "Part Time Job",
    [0, 1]
)

weekly_work_hours = st.number_input(
    "Weekly Work Hours",
    min_value=0, max_value=40, value=0
)

st.subheader("Academic Information")

course_type = st.selectbox(
    "Select Course Type",
    ["STEM", "Arts & Humanities", "Business",
     "Health Sciences", "Law & Social Sciences"]
)

study_mode = st.selectbox(
    "Select Study Mode",
    ["Online", "Full-time", "Part-time"]
)

semester = st.number_input(
    "Semester", min_value=1, max_value=8, value=1
)

international_student = st.selectbox(
    "International Student",
    [0, 1]
)

admission_grade = st.number_input(
    "Admission Grade",
    min_value=5.5, max_value=200.0, value=133.1
)

previous_qualification_grade = st.number_input(
    "Previous Qualification Grade",
    min_value=30.2, max_value=200.0, value=139.6
)

units_enrolled = st.number_input(
    "Units Enrolled", min_value=1, max_value=24, value=13
)

units_passed = st.number_input(
    "Units Passed", min_value=1, max_value=24, value=10
)

units_failed = st.number_input(
    "Units Failed", min_value=0, max_value=17, value=2
)

gpa_semester_1 = st.number_input(
    "GPA Semester 1",
    min_value=0.0, max_value=4.0, value=2.58
)

gpa_semester_2 = st.number_input(
    "GPA Semester 2",
    min_value=0.0, max_value=4.0, value=1.99
)

st.subheader("Student Engagement Information")

attendance_rate = st.number_input(
    "Attendance Rate (%)",
    min_value=0.0, max_value=100.0, value=76.1
)

assignments_submitted_rate = st.number_input(
    "Assignments Submitted Rate (%)",
    min_value=0.0, max_value=100.0, value=72.6
)

library_visits_per_month = st.number_input(
    "Library Visits Per Month",
    min_value=0, max_value=30, value=3
)

lms_logins_per_week = st.number_input(
    "LMS Logins Per Week",
    min_value=0.0, max_value=29.6, value=7.1
)

extracurricular_activities = st.selectbox(
    "Extracurricular Activities",
    [0, 1]
)

missed_deadlines = st.number_input(
    "Missed Deadlines",
    min_value=0, max_value=20, value=2
)

st.subheader("Student Wellbeing Information")

stress_level = st.number_input(
    "Stress Level",
    min_value=1, max_value=10, value=5
)

mental_health_support = st.selectbox(
    "Mental Health Support",
    [0, 1]
)

satisfaction_score = st.number_input(
    "Satisfaction Score",
    min_value=1, max_value=10, value=6
)

commute_time_mins = st.number_input(
    "Commute Time (Minutes)",
    min_value=0, max_value=120, value=16
)

sleep_hours = st.number_input(
    "Sleep Hours",
    min_value=4.0, max_value=10.0, value=6.5
)


###prediction


if st.button("Predict Student Dropout"):

    input_data = {
        "gender": gender,
        "age": age,
        "nationality": nationality,
        "first_generation": first_generation,
        "disability_status": disability_status,
        "family_income_level": family_income_level,
        "scholarship_holder": scholarship_holder,
        "tuition_up_to_date": tuition_up_to_date,
        "part_time_job": part_time_job,
        "weekly_work_hours": weekly_work_hours,
        "course_type": course_type,
        "study_mode": study_mode,
        "semester": semester,
        "international_student": international_student,
        "admission_grade": admission_grade,
        "previous_qualification_grade": previous_qualification_grade,
        "units_enrolled": units_enrolled,
        "units_passed": units_passed,
        "units_failed": units_failed,
        "gpa_semester_1": gpa_semester_1,
        "gpa_semester_2": gpa_semester_2,
        "attendance_rate": attendance_rate,
        "assignments_submitted_rate": assignments_submitted_rate,
        "library_visits_per_month": library_visits_per_month,
        "lms_logins_per_week": lms_logins_per_week,
        "extracurricular_activities": extracurricular_activities,
        "missed_deadlines": missed_deadlines,
        "stress_level": stress_level,
        "mental_health_support": mental_health_support,
        "satisfaction_score": satisfaction_score,
        "commute_time_mins": commute_time_mins,
        "sleep_hours": sleep_hours
    }

    try:
        response = requests.post(
            " http://127.0.0.1:8000/predict",
             json=input_data
             )
        if response.status_code==200:
            result=response.json()

            if result["prediction"]==1:
                  st.warning("Student Likely to Drop Out")
        else:
            st.success("Student Likely to Continue Studies")

    except requests.exceptions.ConnectionError:
            st.error("FastAPI server is not running.")
    

   