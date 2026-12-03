
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Dashboard", layout="wide")

df = pd.read_csv("Copy of Student_Info_Dataset.csv")

st.title("🎓 Student Information Dashboard")
st.write("Student Academic Performance and Information Analysis")


st.sidebar.header("Filter Students")

department = st.sidebar.multiselect(
    "Select Department",
    df["department"].unique(),
    default=df["department"].unique()
)

gender = st.sidebar.multiselect(
    "Select Gender",
    df["gender"].unique(),
    default=df["gender"].unique()
)

year = st.sidebar.multiselect(
    "Select Year",
    df["year_of_study"].unique(),
    default=df["year_of_study"].unique()
)

performance = st.sidebar.multiselect(
    "Performance Level",
    df["performance_level"].unique(),
    default=df["performance_level"].unique()
)


data = df[
    (df["department"].isin(department)) &
    (df["gender"].isin(gender)) &
    (df["year_of_study"].isin(year)) &
    (df["performance_level"].isin(performance))
]


st.subheader("Student Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Students", len(data))
c2.metric("Average GPA", round(data["gpa"].mean(), 2))
c3.metric("Average Attendance", str(round(data["attendance_pct"].mean(), 2)) + "%")
c4.metric("Average Study Hours", round(data["study_hours_per_week"].mean(), 2))

st.divider()


st.subheader("Department-wise Student Count")

dept = data["department"].value_counts()
st.bar_chart(dept)


st.subheader("Student Performance Distribution")

perf = data["performance_level"].value_counts()
st.bar_chart(perf)


st.subheader("Average GPA by Department")

gpa = data.groupby("department")["gpa"].mean()
st.bar_chart(gpa)


st.subheader("Average Attendance by Department")

attendance = data.groupby("department")["attendance_pct"].mean()
st.bar_chart(attendance)


st.subheader("Study Hours by Performance Level")

study = data.groupby("performance_level")["study_hours_per_week"].mean()
st.bar_chart(study)

st.subheader("Student Details")

search = st.text_input("Search Student Name")

if search:
    result = data[data["name"].str.contains(search, case=False, na=False)]
else:
    result = data

st.dataframe(result, use_container_width=True)


csv = data.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Student Data",
    csv,
    "filtered_students.csv",
    "text/csv"
)
