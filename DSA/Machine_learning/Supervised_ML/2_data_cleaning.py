"""
What is Data Preprocessing?
Data preprocessing is the process of cleaning and converting raw data into a suitable format before giving it to a Machine Learning model.

Simple Example:

Suppose we have student records:

Problems:
- Age has a missing value.
- Marks has a missing value.
- Gender contains text instead of numbers.
We need to clean and convert this data before training the model.

"""


# Step 1: Import libraries
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

# Step 2: Create a dataset
data = {
    'Name': ['Rahul', 'Priya', 'Amit', 'Neha', 'Karan'],
    'Age': [25, np.nan, 30, 28, np.nan],
    'Salary': [30000, 40000, np.nan, 35000, 45000],
    'Gender': ['Male', 'Female', 'Male', 'Female', 'Male'],
    'Department': [
        'IT', 'HR', 'Sales', 'IT', 'HR'
    ]
}
df = pd.DataFrame(data)
print(df)


# Step 3: Check missing values
print(df.isnull().sum()) 

# Step 4: Fill missing numerical values
df['Age'] = df['Age'].fillna(
    df['Age'].median()  # set middle value of age   
)

df['Salary'] = df['Salary'].fillna(
    df['Salary'].mean()  # set average value of age
)


# Step 5: Apply Label Encoding   set lable in 0 - 1 
le = LabelEncoder()
df['Gender_Encoded'] = le.fit_transform(
    df['Gender']
)
print(df)


# Step 6: Apply One-Hot Encoding
df = pd.get_dummies(
    df,
    columns=['Department'],
    dtype=int
)
print(df)


# Step 7: Check final dataset
print("Final Dataset:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

