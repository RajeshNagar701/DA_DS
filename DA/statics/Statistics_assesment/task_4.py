
import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv("State_assesment/task3_student_performance.csv")

marks = pd.to_numeric(
    df["Final_Exam_Marks"],
    errors="coerce"
).dropna()

population_mean = 60
alpha = 0.05


sample_mean = marks.mean()
sample_std = marks.std()
sample_size = len(marks)

print("===== ONE SAMPLE T-TEST =====")

print("\nSample Mean:", round(sample_mean, 2))
print("Sample Standard Deviation:", round(sample_std, 2))
print("Sample Size:", sample_size)
print("Hypothesized Mean:", population_mean)

t_statistic, p_value = stats.ttest_1samp(
    marks,
    popmean=population_mean,
    alternative="two-sided"
)

# Display test results
print("\nT-Statistic:", round(t_statistic, 4))
print("P-Value:", round(p_value, 6))
print("Significance Level:", alpha)


print("\n===== HYPOTHESIS TEST RESULT =====")

if p_value < alpha:
    print("Reject the Null Hypothesis (H0)")
    print("Average marks are significantly different from 60.")
else:
    print("Fail to Reject the Null Hypothesis (H0)")
    print("There is not enough evidence that average marks differ from 60.")
