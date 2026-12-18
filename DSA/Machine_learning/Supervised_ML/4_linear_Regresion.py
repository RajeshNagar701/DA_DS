"""

Predict Employee Salary Based on Years of Experience.

"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

Step 3: Create Dataset
data = {
    'Experience': [
        1, 2, 3, 4, 5,
        6, 7, 8, 9, 10
    ],

    'Salary': [
        20000, 25000, 30000, 35000, 40000,
        45000, 50000, 55000, 60000, 65000
    ]
}

df = pd.DataFrame(data)

print(df)

# Step 4: Separate Independent and Dependent Variables
X = df[['Experience']]

y = df['Salary']

print("Independent Variable:")
print(X)

print("Dependent Variable:")
print(y)


# Step 5: Split Training and Testing Data
# We divide the dataset into two parts:
# - 80% Training Data
# - 20% Testing Data :  test_size=0.2
#  random_state=42   : same split every time & input data and its order remain unchanged.

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2, # 20% of dataSet for testing 
    random_state=42 # you get the same split every time,
                    # provided the input data and its order remain unchanged.
)

print("Training Data:", len(X_train))
print("Testing Data:", len(X_test))



# Step 6: Create and Train the Model
# Here:
# - LinearRegression() creates the model.
# - fit() trains the model.
# - The model learns the relationship between experience and salary.

model = LinearRegression()  # creates the model

model.fit(X_train, y_train)  # trains the model.

print("Model Training Completed!")


# Step 7: Find Slope and Intercept
print("Slope:", model.coef_[0])  # Stores the learned coefficients (slopes) [0] = Retrieves the first coefficient.

print("Intercept:", model.intercept_) 


# Therefore, the learned equation is: Salary = 15000 + 5000(Experience)



# Step 8: Make Predictions
# y_pred = model.predict(X_test)

print("Actual Salary:")
print(y_test.values)

print("Predicted Salary:")
print(y_pred)



# Step 9: Predict Salary for a New Employee
# Suppose a new employee has 12 years of experience.
new_employee = pd.DataFrame({
    'Experience': [12]
})

predicted_salary = model.predict(new_employee)

print("Predicted Salary:", predicted_salary[0])