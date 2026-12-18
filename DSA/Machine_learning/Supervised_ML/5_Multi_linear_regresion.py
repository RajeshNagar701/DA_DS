"""

What is Multiple Linear Regression?

Multiple Linear Regression is a Supervised Machine Learning algorithm used to predict 
one continuous numerical output using two or more independent variables (features).

Simple Example: House Price Prediction

Suppose we want to predict house prices based on:

House Area
Number of Bedrooms
House Age
Distance from City


How Multiple Linear Regression Works

The algorithm follows these steps:

Collect a dataset containing multiple features.
Identify independent variables (X) and dependent variable (Y).
Divide data into training and testing sets.
Train the Linear Regression model.
Calculate coefficients and intercept.
Predict new numerical values.
Evaluate model performance.

"""

#Step 2: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


#Step 3: Create Dataset

data = {
    'Area': [
        500, 600, 700, 800, 900,
        1000, 1100, 1200, 1300, 1400,
        1500, 1600, 1700, 1800, 1900
    ],

    'Bedrooms': [
        1, 1, 2, 2, 2,
        2, 3, 3, 3, 3,
        3, 4, 4, 4, 4
    ],

    'Age': [
        15, 12, 10, 8, 7,
        6, 5, 5, 4, 4,
        3, 3, 2, 2, 1
    ],

    'Price': [
        20, 24, 29, 33, 37,
        41, 47, 50, 54, 58,
        63, 68, 72, 77, 82
    ]
}

df = pd.DataFrame(data)

print(df)


#Step 4: Separate Independent and Dependent Variables
X = df[['Area', 'Bedrooms', 'Age']]
y = df['Price']

print("Independent Variables:")
print(X.head())

print("Dependent Variable:")
print(y.head())



# Step 5: Split Training and Testing Data
# Explanation:
# - 80% data is used for training.
# - 20% data is used for testing.

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training Records:", len(X_train))

print("Testing Records:", len(X_test))


#Step 6: Create and Train Model : The model learns the relationship between house area, bedrooms, age and price.
model = LinearRegression()  # provide model training algoritham
model.fit(X_train, y_train) # train model

print("Multiple Linear Regression Model Trained!")


# Step 7: Display Coefficients and Intercept
print("Intercept:", model.intercept_) 

print("\nCoefficients:")

for feature, coefficient in zip(
    X.columns,
    model.coef_
):
    print(feature, ":", coefficient)
    


# Understanding:
# - Intercept = Starting value estimated by the model.
# - Area coefficient = Effect of area on predicted price.
# - Bedrooms coefficient = Effect of bedrooms on predicted price.
# - Age coefficient = Effect of house age on predicted price.
# The coefficients are learned from the training data; they will not necessarily match the illustrative equation in Section 3.    
    
    
    
#Step 8: Make Predictions
y_pred = model.predict(X_test)

print("Actual Prices:")
print(y_test.values)

print("\nPredicted Prices:")
print(y_pred)


# Step 9: Predict a New House Price
# Suppose a customer wants to purchase a house with:
# - Area = 2000 sq. ft.
# - Bedrooms = 4
# - Age = 2 years    


new_house = pd.DataFrame({
    'Area': [2000],
    'Bedrooms': [4],
    'Age': [2]
})

predicted_price = model.predict(new_house)

print(
    "Predicted House Price:",
    predicted_price[0],
    "Lakhs"
)




#Step 10: Evaluate Model Performance
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)




#Step 11: Visualize Actual vs Predicted Prices
plt.figure(figsize=(8, 5))

plt.scatter(
    y_test,
    y_pred,
    color='blue'
)

plt.xlabel("Actual House Price")

plt.ylabel("Predicted House Price")

plt.title("Actual vs Predicted House Prices")

plt.grid(True)

plt.show()