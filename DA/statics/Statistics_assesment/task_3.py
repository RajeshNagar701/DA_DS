
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("State_assesment/task3_student_performance.csv")

numeric_df = df.select_dtypes(include="number")


corr_study = df["Study_Hours"].corr(
    df["Final_Exam_Marks"], method="pearson"
)

corr_attendance = df["Attendance"].corr(
    df["Final_Exam_Marks"], method="pearson"
)

corr_assignment = df["Assignment_Score"].corr(
    df["Final_Exam_Marks"], method="pearson"
)

#Display individual correlations
print("===== PEARSON CORRELATION ANALYSIS =====")

print("\n1. Study Hours vs Final Exam Marks:")
print(round(corr_study, 4))

print("\n2. Attendance vs Final Exam Marks:")
print(round(corr_attendance, 4))

print("\n3. Assignment Score vs Final Exam Marks:")
print(round(corr_assignment, 4))

correlation_matrix = numeric_df.corr(method="pearson")

print("\n===== CORRELATION MATRIX =====")
print(correlation_matrix.round(4))

target_corr = correlation_matrix["Final_Exam_Marks"].drop(
    "Final_Exam_Marks"
)

strongest_variable = target_corr.abs().idxmax()
strongest_value = target_corr[strongest_variable]

print("\n===== STRONGEST RELATIONSHIP =====")
print("Variable:", strongest_variable)
print("Correlation:", round(strongest_value, 4))
