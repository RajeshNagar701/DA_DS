
import pandas as pd
import numpy as np


df = pd.read_csv("State_assesment/task3_student_performance.csv")

df = df[["Attendance", "Final_Exam_Marks"]].dropna()
total_students = len(df)

# Step 4: Define conditions
attendance_above_80 = df["Attendance"] > 80
marks_above_70 = df["Final_Exam_Marks"] > 70

prob_attendance = attendance_above_80.sum() / total_students
prob_marks = marks_above_70.sum() / total_students
both_conditions = attendance_above_80 & marks_above_70

prob_both = both_conditions.sum() / total_students


students_attendance_above_80 = attendance_above_80.sum()

if students_attendance_above_80 > 0:
    prob_conditional = (
        both_conditions.sum() / students_attendance_above_80
    )
else:
    prob_conditional = np.nan

# Display results

print("===== PROBABILITY ANALYSIS =====")

print("\nTotal Students:", total_students)

print("\n1. Probability of Attendance Above 80%")
print("Students:", attendance_above_80.sum())
print("Probability:", round(prob_attendance, 4))
print("Percentage:", round(prob_attendance * 100, 2), "%")

print("\n2. Probability of Scoring Above 70")
print("Students:", marks_above_70.sum())
print("Probability:", round(prob_marks, 4))
print("Percentage:", round(prob_marks * 100, 2), "%")

print("\n3. Probability of Both Conditions")
print("Students:", both_conditions.sum())
print("Probability:", round(prob_both, 4))
print("Percentage:", round(prob_both * 100, 2), "%")

print("\n4. Conditional Probability")
print("Students with attendance above 80%:",
      students_attendance_above_80)

print("Students satisfying both conditions:",
      both_conditions.sum())

print("Conditional Probability:",
      round(prob_conditional, 4))

print("Percentage:",
      round(prob_conditional * 100, 2), "%")
