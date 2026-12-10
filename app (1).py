
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# Page settings
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Student Performance Analysis")
st.write("Analyze student academic performance using data analytics.")

# Load dataset
if not os.path.exists("students.csv"):
    st.error("students.csv not found. Please add it to the project folder.")
    st.stop()

df = pd.read_csv("students.csv")

# Calculate required columns if missing
subjects = ["Maths", "Science", "English"]

df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df["Total"] / len(subjects)

df["Status"] = df["Average"].apply(
    lambda marks: "Pass" if marks >= 40
    else "Needs Improvement"
)

# Sidebar
st.sidebar.header("Dashboard Filters")

student_ids = st.sidebar.multiselect(
    "Select Students",
    options=df["Student_ID"].tolist(),
    default=df["Student_ID"].tolist()
)

filtered_df = df[df["Student_ID"].isin(student_ids)]

if filtered_df.empty:
    st.warning("Please select at least one student.")
    st.stop()

# Dashboard metrics
st.subheader("Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", len(filtered_df))
col2.metric("Average Marks", round(filtered_df["Average"].mean(), 2))
col3.metric("Highest Marks", filtered_df["Total"].max())
col4.metric("Pass Count", (filtered_df["Status"] == "Pass").sum())

st.divider()

# Subject-wise analysis
st.subheader("Subject-wise Average Marks")

average_marks = filtered_df[subjects].mean()

fig, ax = plt.subplots(figsize=(7, 4))
average_marks.plot(kind="bar", ax=ax)

ax.set_ylabel("Average Marks")
ax.set_xlabel("Subjects")
ax.set_ylim(0, 100)

st.pyplot(fig)
plt.close(fig)

# Attendance analysis
st.subheader("Attendance vs Academic Performance")

fig, ax = plt.subplots(figsize=(7, 4))

ax.scatter(
    filtered_df["Attendance"],
    filtered_df["Average"]
)

ax.set_xlabel("Attendance (%)")
ax.set_ylabel("Average Marks")
ax.set_title("Attendance vs Average Marks")

st.pyplot(fig)
plt.close(fig)

# Student records
st.subheader("Student Records")

st.dataframe(filtered_df, use_container_width=True)

# Download option
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Student Report",
    data=csv,
    file_name="student_report.csv",
    mime="text/csv"
)

st.success("Student Performance Dashboard is ready!")
