
import pandas as pd
import random

# Generate reproducible sample data
random.seed(42)

students = []

for i in range(1, 201):

    student_id = f"S{i:03d}"

    study_hours = round(random.uniform(1, 10), 1)

    attendance = random.randint(50, 100)

    previous_marks = random.randint(35, 95)

    final_marks = (
        0.45 * previous_marks
        + 0.25 * attendance
        + 2.5 * study_hours
        + random.gauss(0, 7)
    )

    final_marks = round(max(0, min(100, final_marks)), 1)

    if final_marks >= 80:
        performance = "Good"
    elif final_marks >= 60:
        performance = "Average"
    else:
        performance = "Needs Improvement"

    students.append({
        "Student_ID": student_id,
        "Study_Hours": study_hours,
        "Attendance": attendance,
        "Previous_Marks": previous_marks,
        "Final_Marks": final_marks,
        "Performance": performance
    })

# Create DataFrame
df = pd.DataFrame(students)

# Save the dataset
df.to_csv("student_performance.csv", index=False)

print("Successfully generated 200 student records!")
print(df.head())
print("Dataset shape:", df.shape)
