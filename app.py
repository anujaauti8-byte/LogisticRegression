import streamlit as st
import pandas as pd
import joblib

# --------------------------
# Required for loading model
# --------------------------

drop_cols = ['EmployeeCount', 'EmployeeNumber', 'Over18', 'StandardHours']

def binary_cleanup(data):
    data = data.copy()
    data['Gender'] = data['Gender'].map({'Male': 1, 'Female': 0})
    data['OverTime'] = data['OverTime'].map({'Yes': 1, 'No': 0})
    return data.drop(columns=drop_cols, errors='ignore')

# Load model
model = joblib.load("Attrition_model_joblib")

st.title("Employee Attrition Prediction")

# Numerical Inputs
Age = st.number_input("Age", 18, 100, 30)
DailyRate = st.number_input("Daily Rate", value=500)
DistanceFromHome = st.number_input("Distance From Home", value=5)
Education = st.number_input("Education", 1, 5, 3)
EnvironmentSatisfaction = st.number_input("Environment Satisfaction", 1, 4, 3)
HourlyRate = st.number_input("Hourly Rate", value=50)
JobInvolvement = st.number_input("Job Involvement", 1, 4, 3)
JobLevel = st.number_input("Job Level", 1, 5, 2)
JobSatisfaction = st.number_input("Job Satisfaction", 1, 4, 3)
MonthlyIncome = st.number_input("Monthly Income", value=5000)
MonthlyRate = st.number_input("Monthly Rate", value=10000)
NumCompaniesWorked = st.number_input("Number of Companies Worked", value=2)
PercentSalaryHike = st.number_input("Percent Salary Hike", value=15)
PerformanceRating = st.number_input("Performance Rating", value=3)
RelationshipSatisfaction = st.number_input("Relationship Satisfaction", 1, 4, 3)
StockOptionLevel = st.number_input("Stock Option Level", value=1)
TotalWorkingYears = st.number_input("Total Working Years", value=10)
TrainingTimesLastYear = st.number_input("Training Times Last Year", value=2)
WorkLifeBalance = st.number_input("Work Life Balance", 1, 4, 3)
YearsAtCompany = st.number_input("Years At Company", value=5)
YearsInCurrentRole = st.number_input("Years In Current Role", value=3)
YearsSinceLastPromotion = st.number_input("Years Since Last Promotion", value=1)
YearsWithCurrManager = st.number_input("Years With Current Manager", value=3)

# Categorical Inputs
BusinessTravel = st.selectbox(
    "Business Travel",
    ["Travel_Rarely", "Travel_Frequently", "Non-Travel"]
)

Department = st.selectbox(
    "Department",
    ["Sales", "Research & Development", "Human Resources"]
)

EducationField = st.selectbox(
    "Education Field",
    ["Life Sciences", "Medical", "Marketing",
     "Technical Degree", "Human Resources", "Other"]
)

JobRole = st.selectbox(
    "Job Role",
    ["Sales Executive", "Research Scientist",
     "Laboratory Technician", "Manufacturing Director",
     "Healthcare Representative", "Manager",
     "Sales Representative", "Research Director",
     "Human Resources"]
)

MaritalStatus = st.selectbox(
    "Marital Status",
    ["Single", "Married", "Divorced"]
)

Gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

OverTime = st.selectbox(
    "OverTime",
    ["Yes", "No"]
)

# Columns dropped during training
EmployeeCount = 1
EmployeeNumber = 1
Over18 = "Y"
StandardHours = 80

# Prediction
if st.button("Predict Attrition"):

    data = pd.DataFrame({
        'Age': [Age],
        'DailyRate': [DailyRate],
        'DistanceFromHome': [DistanceFromHome],
        'Education': [Education],
        'EnvironmentSatisfaction': [EnvironmentSatisfaction],
        'HourlyRate': [HourlyRate],
        'JobInvolvement': [JobInvolvement],
        'JobLevel': [JobLevel],
        'JobSatisfaction': [JobSatisfaction],
        'MonthlyIncome': [MonthlyIncome],
        'MonthlyRate': [MonthlyRate],
        'NumCompaniesWorked': [NumCompaniesWorked],
        'PercentSalaryHike': [PercentSalaryHike],
        'PerformanceRating': [PerformanceRating],
        'RelationshipSatisfaction': [RelationshipSatisfaction],
        'StockOptionLevel': [StockOptionLevel],
        'TotalWorkingYears': [TotalWorkingYears],
        'TrainingTimesLastYear': [TrainingTimesLastYear],
        'WorkLifeBalance': [WorkLifeBalance],
        'YearsAtCompany': [YearsAtCompany],
        'YearsInCurrentRole': [YearsInCurrentRole],
        'YearsSinceLastPromotion': [YearsSinceLastPromotion],
        'YearsWithCurrManager': [YearsWithCurrManager],
        'BusinessTravel': [BusinessTravel],
        'Department': [Department],
        'EducationField': [EducationField],
        'JobRole': [JobRole],
        'MaritalStatus': [MaritalStatus],
        'Gender': [Gender],
        'OverTime': [OverTime],

        # Required because binary_cleanup drops them
        'EmployeeCount': [EmployeeCount],
        'EmployeeNumber': [EmployeeNumber],
        'Over18': [Over18],
        'StandardHours': [StandardHours]
    })

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("Attrition: YES")
    else:
        st.success("Attrition: NO")