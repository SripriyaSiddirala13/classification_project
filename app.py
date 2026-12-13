
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import joblib

# Create FastAPI application
app = FastAPI(title="student_dropout_risk_2026")

# Enable CORS for Vercel frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)
# Load trained ML pipeline
model = joblib.load("student_dropout_risk_2026_pipeline.pkl")


#Input data format
class StudentDropoutData(BaseModel):
    person_id: int
    age: int
    gender: str
    nationality: str
    first_generation: int
    disability_status: int
    family_income_level: str
    scholarship_holder: int
    tuition_up_to_date: int
    part_time_job: int
    weekly_work_hours: int
    course_type: str
    study_mode: str
    semester: int
    international_student: int
    admission_grade: float
    previous_qualification_grade: float
    units_enrolled: int
    units_passed: int
    units_failed: int
    gpa_semester_1: float
    gpa_semester_2: float
    attendance_rate: float
    assignments_submitted_rate: float
    library_visits_per_month: int
    lms_logins_per_week: float
    extracurricular_activities: int
    missed_deadlines: int
    stress_level: int
    mental_health_support: int
    satisfaction_score: int
    commute_time_mins: int
    sleep_hours: float


    # Prediction API
@app.post("/predict")
def predict(data: StudentDropoutData):

    input_data = pd.DataFrame([{
        "Person ID": data.person_id,
        "Age": data.age,
        "Gender": data.gender,
        "Nationality": data.nationality,
        "First Generation": data.first_generation,
        "Disability Status": data.disability_status,
        "Family Income Level": data.family_income_level,
        "Scholarship Holder": data.scholarship_holder,
        "Tuition Up To Date": data.tuition_up_to_date,
        "Part Time Job": data.part_time_job,
        "Weekly Work Hours": data.weekly_work_hours,
        "Course Type": data.course_type,
        "Study Mode": data.study_mode,
        "Semester": data.semester,
        "International Student": data.international_student,
        "Admission Grade": data.admission_grade,
        "Previous Qualification Grade": data.previous_qualification_grade,
        "Units Enrolled": data.units_enrolled,
        "Units Passed": data.units_passed,
        "Units Failed": data.units_failed,
        "GPA Semester 1": data.gpa_semester_1,
        "GPA Semester 2": data.gpa_semester_2,
        "Attendance Rate": data.attendance_rate,
        "Assignments Submitted Rate": data.assignments_submitted_rate,
        "Library Visits Per Month": data.library_visits_per_month,
        "LMS Logins Per Week": data.lms_logins_per_week,
        "Extracurricular Activities": data.extracurricular_activities,
        "Missed Deadlines": data.missed_deadlines,
        "Stress Level": data.stress_level,
        "Mental Health Support": data.mental_health_support,
        "Satisfaction Score": data.satisfaction_score,
        "Commute Time (Mins)": data.commute_time_mins,
        "Sleep Hours": data.sleep_hours,
    }])

    prediction = int(model.predict(input_data)[0])

    result = (
    "Student Likely to Drop Out"
    if prediction == 1
    else "Student Likely to Continue Studies"
)

    return {
    "prediction": int(prediction),
    "result": result
}