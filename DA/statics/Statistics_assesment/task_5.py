
import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv("State_assesment/task3_student_performance.csv")

df["Final_Exam_Marks"] = pd.to_numeric(
    df["Final_Exam_Marks"],
    errors="coerce"
)

data = df.dropna(
    subset=["Student_ID", "Final_Exam_Marks"]
).copy()

marks = data["Final_Exam_Marks"]
mean_value = marks.mean()
std_value = marks.std(ddof=1)
sample_size = len(marks)
standard_error = stats.sem(marks)
confidence_level = 0.95

lower_limit, upper_limit = stats.t.interval(
    confidence_level,
    df=sample_size - 1,
    loc=mean_value,
    scale=standard_error
)

data["Z_Score"] = (
    (data["Final_Exam_Marks"] - mean_value) / std_value
)

unusual_students = data[
    data["Z_Score"].abs() > 2
].copy()


unusual_students["Performance"] = np.where(
    unusual_students["Z_Score"] > 2,
    "Unusually High",
    "Unusually Low"
)

# Display statistical results
print("===== CONFIDENCE INTERVAL ANALYSIS =====")

print("Total Students:", sample_size)
print("Mean:", round(mean_value, 2))
print("Sample Standard Deviation:", round(std_value, 4))
print("Standard Error:", round(standard_error, 4))

print("\n95% CONFIDENCE INTERVAL")
print("Lower Limit:", round(lower_limit, 2))
print("Upper Limit:", round(upper_limit, 2))

print("\n===== Z-SCORE ANALYSIS =====")
print(data[
    ["Student_ID", "Final_Exam_Marks", "Z_Score"]
].round(3).to_string(index=False))


print("\n===== UNUSUAL STUDENT MARKS =====")
print(unusual_students[
    ["Student_ID", "Final_Exam_Marks",
     "Z_Score", "Performance"]
].round(3).to_string(index=False))

print("\nTotal Unusual Students:", len(unusual_students))

data.to_csv("State_assesment/task3_student_performance.csv", index=False)
print("\nZ-score analysis saved successfully!")
