
import pandas as pd
import numpy as np


df = pd.read_csv("State_assesment/task3_student_performance.csv")

marks = pd.to_numeric(df["Final_Exam_Marks"], errors="coerce").dropna()

mean_value = marks.mean()
median_value = marks.median()
mode_value = marks.mode()


minimum = marks.min()
maximum = marks.max()
data_range = maximum - minimum

variance = marks.var()
std_deviation = marks.std()


Q1 = marks.quantile(0.25)
Q2 = marks.quantile(0.50)
Q3 = marks.quantile(0.75)

IQR = Q3 - Q1


skewness = marks.skew()

# Display Results
print("===== DESCRIPTIVE STATISTICAL ANALYSIS =====")

print("\n1. Mean, Median and Mode")
print("Mean:", round(mean_value, 2))
print("Median:", round(median_value, 2))
print("Mode:", mode_value.tolist())

print("\n2. Minimum, Maximum and Range")
print("Minimum:", minimum)
print("Maximum:", maximum)
print("Range:", round(data_range, 2))

print("\n3. Variance and Standard Deviation")
print("Variance:", round(variance, 2))
print("Standard Deviation:", round(std_deviation, 2))

print("\n4. Quartiles and IQR")
print("Q1:", round(Q1, 2))
print("Q2:", round(Q2, 2))
print("Q3:", round(Q3, 2))
print("IQR:", round(IQR, 2))

print("\n5. Skewness")
print("Skewness:", round(skewness, 4))

if skewness > 0:
    print("Distribution is Positively Skewed")
elif skewness < 0:
    print("Distribution is Negatively Skewed")
else:
    print("Distribution is Symmetrical")
