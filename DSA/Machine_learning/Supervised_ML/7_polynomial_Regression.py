"""
How Does Polynomial Regression Work?
Step-by-step process:
1. Collect the dataset.
2. Separate input features and target variable.
3. Split the data into training and testing sets.
4. Convert input features into polynomial features.
5. Train a Linear Regression model on the transformed features.
6. Predict output values.
7. Evaluate the model using MAE, RMSE, and R².
8. Compare different polynomial degrees.

    Important concept: Polynomial Regression uses Linear Regression internally. It creates additional features 
    such as \(x^2\), \(x^3\), and then learns their coefficients.


"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline

from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

#Step 3: Create Dataset
np.random.seed(42) 
experience = np.arange(1, 21)

salary = (
    20000
    + 5000 * experience
    + 1500 * experience ** 2
    + np.random.normal(0, 10000, 20)
)

df = pd.DataFrame({
    'Experience': experience,
    'Salary': salary
})

print(df.head())


#Step 4: Visualize Dataset
plt.figure(figsize=(8, 5))

plt.scatter(
    df['Experience'],
    df['Salary']
)

plt.xlabel("Years of Experience")
plt.ylabel("Salary")

plt.title("Experience vs Salary")

plt.show()
#Observation: Look for a curved relationship between experience and salary.


#Step 5: Separate Features and Target
X = df[['Experience']]

y = df['Salary']

#Step 6: Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training:", X_train.shape)
print("Testing:", X_test.shape)

#Step 7: Train Linear Regression Model

linear_model = LinearRegression()   # model algorithm assign
linear_model.fit(X_train, y_train)  # train model
linear_pred = linear_model.predict(X_test)

Step 8: Train Polynomial Regression Model
poly_model = make_pipeline(
    PolynomialFeatures(degree=2, include_bias=False),
    LinearRegression()
) 

# With degree 2, it creates an additional squared feature.
#  input 4 the  4 square i = 16


poly_model.fit(X_train, y_train) 

poly_pred = poly_model.predict(X_test)


# Step 9: Evaluate Both Models
def evaluate_model(name, actual, predicted):

    mae = mean_absolute_error(actual, predicted)

    mse = mean_squared_error(actual, predicted)

    rmse = np.sqrt(mse)

    r2 = r2_score(actual, predicted)

    print("\n", name)
    print("MAE:", mae)
    print("MSE:", mse)
    print("RMSE:", rmse)
    print("R2 Score:", r2)


evaluate_model(
    "Linear Regression",
    y_test,
    linear_pred
)

evaluate_model(
    "Polynomial Regression",
    y_test,
    poly_pred
)