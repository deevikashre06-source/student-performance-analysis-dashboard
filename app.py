# Import required libraries
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Configure dashboard page
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Student Performance Analysis Dashboard")

st.markdown("""
### Welcome to the Student Analytics Platform!

This dashboard analyzes student academic performance using
study hours, attendance, previous marks, and final marks.

**Objective:** To identify performance patterns and understand
the relationship between student attendance, study habits,
and academic results.
""")

st.divider()

# Load the student dataset
df = pd.read_csv("student_performance.csv")

# Add performance status
df["Performance_Status"] = df["Final_Marks"].apply(
    lambda marks: "Excellent" if marks >= 90
    else "Good" if marks >= 80
    else "Average" if marks >= 60
    else "Needs Improvement"
)

# Display the dataset
st.subheader("Student Dataset")
# Attendance filter in sidebar
st.sidebar.header("Student Filters")

min_attendance = st.sidebar.slider(
    "Minimum Attendance (%)",
    min_value=0,
    max_value=100,
    value=0
)

attendance_filtered_df = df[
    df["Attendance"] >= min_attendance
]

# Display performance summary in sidebar
st.sidebar.subheader("Performance Summary")

performance_summary = attendance_filtered_df["Performance"].value_counts()

st.sidebar.write(performance_summary)

st.subheader("Student Dataset")
st.dataframe(attendance_filtered_df)
# Calculate student performance statistics
total_students = df.shape[0]
average_marks = df["Final_Marks"].mean()
average_attendance = df["Attendance"].mean()
highest_marks = df["Final_Marks"].max()

# Display dashboard metrics
st.subheader("Student Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", total_students)
col2.metric("Average Marks", round(average_marks, 2))
col3.metric("Average Attendance", str(round(average_attendance, 2)) + "%")
col4.metric("Highest Marks", highest_marks)
# Study Hours vs Final Marks
st.subheader("Study Hours vs Final Marks")

fig, ax = plt.subplots()

ax.scatter(df["Study_Hours"], df["Final_Marks"])

ax.set_xlabel("Study Hours")
ax.set_ylabel("Final Marks")
ax.set_title("Relationship between Study Hours and Final Marks")

st.pyplot(fig)

plt.close(fig)
# Attendance vs Final Marks
st.subheader("Attendance vs Final Marks")

fig, ax = plt.subplots()

ax.scatter(df["Attendance"], df["Final_Marks"])

ax.set_xlabel("Attendance (%)")
ax.set_ylabel("Final Marks")
ax.set_title("Relationship between Attendance and Final Marks")

st.pyplot(fig)

plt.close(fig)

st.divider()
st.header("📈 Student Performance Visualizations")

# Student-wise Final Marks
st.subheader("Student-wise Final Marks")

# Top 20 Students by Final Marks
top_20_chart = df.nlargest(20, "Final_Marks").sort_values("Final_Marks")

fig, ax = plt.subplots(figsize=(10, 8))

ax.barh(
    top_20_chart["Student_ID"],
    top_20_chart["Final_Marks"]
)

ax.set_xlabel("Final Marks")
ax.set_ylabel("Student ID")
ax.set_title("Top 20 Students by Final Marks")
ax.set_xlim(0, 100)

st.pyplot(fig)
plt.close(fig)
# Performance Category Distribution
st.subheader("Student Performance Distribution")

performance_counts = df["Performance"].value_counts()

fig, ax = plt.subplots()

ax.bar(performance_counts.index, performance_counts.values)

ax.set_xlabel("Performance Category")
ax.set_ylabel("Number of Students")
ax.set_title("Students in Each Performance Category")

st.pyplot(fig)

plt.close(fig)
# Performance Category Pie Chart
st.subheader("Performance Category Breakdown")

fig, ax = plt.subplots()

ax.pie(
    performance_counts.values,
    labels=performance_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

ax.set_title("Percentage of Students in Each Category")

st.pyplot(fig)

plt.close(fig)

# Top 3 Performing Students
st.subheader("Top 3 Performing Students")

top_students = df.nlargest(3, "Final_Marks")

st.dataframe(
    top_students[["Student_ID", "Final_Marks", "Attendance", "Performance"]]
)

# Average Marks by Performance Category
st.subheader("Average Marks by Performance Category")

category_average = df.groupby("Performance")["Final_Marks"].mean()

st.bar_chart(category_average)

# Search Student by ID
st.subheader("Search Student")

search_id = st.text_input("Enter Student ID (Example: S001)")

if search_id:
    search_result = df[
        df["Student_ID"].str.upper() == search_id.strip().upper()
    ]

    if not search_result.empty:
        st.success("Student Found!")
        st.dataframe(search_result)
    else:
        st.warning("Student ID not found. Please try again.")

st.divider()
st.header("🔍 Interactive Student Analysis")

# Individual Student Analysis
st.subheader("Explore Individual Student Performance")

# Create a dropdown to select a student
selected_student = st.selectbox(
    "Select Student ID",
    df["Student_ID"]
)

# Display the selected student's details
student_details = df[df["Student_ID"] == selected_student]

st.write("Selected Student Details:")
st.dataframe(student_details)
# Filter students by performance category
st.subheader("Filter Students by Performance")

selected_performance = st.selectbox(
    "Select Performance Category",
    df["Performance"].unique()
)

filtered_students = df[
    df["Performance"] == selected_performance
]

st.dataframe(filtered_students)

# Download filtered student data
csv = filtered_students.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Student Report",
    data=csv,
    file_name="student_performance_report.csv",
    mime="text/csv"
)

# Download complete student dataset
full_csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Complete Dataset",
    data=full_csv,
    file_name="complete_student_dataset.csv",
    mime="text/csv"
)

st.divider()
st.header("💡 Analytical Insights")

# Key Insights
st.subheader("Key Insights")

st.write(
    "1. Average student attendance is",
    round(average_attendance, 2),
    "%"
)

st.write(
    "2. Average final marks are",
    round(average_marks, 2)
)

st.write(
    "3. The highest final mark achieved is",
    highest_marks
)

correlation = df["Study_Hours"].corr(df["Final_Marks"])

st.write(
    "4. Correlation between study hours and final marks:",
    round(correlation, 2)
)



# Compare attendance and study hours correlations
attendance_correlation = df["Attendance"].corr(df["Final_Marks"])

st.write(
    "5. Correlation between attendance and final marks:",
    round(attendance_correlation, 2)
)

# Compare the two relationships
if abs(attendance_correlation) > abs(correlation):
    st.info("Attendance has a stronger linear relationship with final marks in this dataset.")
elif abs(correlation) > abs(attendance_correlation):
    st.info("Study hours have a stronger linear relationship with final marks in this dataset.")
else:
    st.info("Both variables have an equal linear correlation with final marks.")

# Students Requiring Attention
st.subheader("Students Requiring Academic Attention")

attention_students = df[
    (df["Attendance"] < 75) |
    (df["Final_Marks"] < 60)
]

st.write(
    "Students with attendance below 75% or final marks below 60:"
)

st.dataframe(attention_students)

st.metric(
    "Students Requiring Attention",
    len(attention_students)
)


