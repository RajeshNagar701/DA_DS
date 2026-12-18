"""
What is Data Preprocessing Part 2?
In the previous session, we learned how to handle missing values and convert categorical data into numerical values.

In this session, we will learn three important techniques:
1. Feature Scaling: (in one Range) Convert numerical values into a common scale like 0 to 1 .
        Normalization : Min-Max 0 to 1
		Standardization : Uses mean and standard deviation
  
2. Feature Selection: Select the most useful columns for machine learning.
3. Outlier Detection: Identify unusually high or low values in a dataset.

These techniques help improve data quality and model performance.

"""

# Step 1: Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.feature_selection import SelectKBest, f_regression


#Step 2: Create dataset
data = {
    'Age': [22, 25, 28, 30, 35, 40, 45, 50, 29, 32],
    'Experience': [1, 2, 4, 5, 10, 15, 18, 22, 5, 7],
    'Department_Code': [1, 2, 1, 3, 2, 1, 3, 2, 1, 3],
    'Salary': [
        20000, 25000, 30000, 35000, 45000,
        55000, 65000, 80000, 32000, 500000
    ]
}

df = pd.DataFrame(data)

print(df)


# Step 3: Check dataset information
print(df.info())

print(df.describe())


# Step 4: Detect outliers
Q1 = df['Salary'].quantile(0.25)

Q3 = df['Salary'].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR

upper = Q3 + 1.5 * IQR

print("Outliers:")

print(
    df[
        (df['Salary'] < lower) |
        (df['Salary'] > upper)
    ]
)

# Step 5: Handle outliers using capping
df['Salary'] = df['Salary'].clip(
    lower=lower,
    upper=upper
)
print(df)


# Step 6: Apply Min-Max Scaling
scaler = MinMaxScaler()

df['Salary_Normalized'] = scaler.fit_transform(
    df[['Salary']]
)

print(df)


# Step 7: Apply Standardization  Uses mean 0 and standard deviation 1
standard = StandardScaler()

df['Salary_Standardized'] = standard.fit_transform(
    df[['Salary']]
)

print(df)


#Step 8: Perform Feature Selection
X = df[
    ['Age', 'Experience', 'Department_Code']
]

y = df['Salary']

selector = SelectKBest(
    score_func=f_regression,
    k=2     # This tells Python to select only two feature
)

selector.fit(X, y)

selected = X.columns[selector.get_support()]

print("Selected Features:")
    
print(selected)


#Step 9: Visualize the results
plt.figure(figsize=(10, 5))

sns.boxplot(x=df['Salary'])

plt.title("Employee Salary After Outlier Capping")

plt.show()