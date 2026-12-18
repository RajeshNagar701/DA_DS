"""
What is Regularization?
Regularization is a technique used in Machine Learning to reduce 
model complexity and help prevent overfitting.

In simple words:

Regularization discourages a model from assigning unnecessarily 
large values to its coefficients.

Example:

Suppose we build a house price prediction model using 20 input features:

Some features may be unnecessary or less useful. 
The model might assign very large coefficients to fit the training data too closely.

Regularization adds a penalty to the model's objective function 
to control coefficient sizes.

Why Do We Need Regularization?
Consider a model that performs very well on training data but poorly on testing data.

Types of Regularization
There are three important regularization techniques:

L1  
Lasso Regression  : MAKE 0 value of column
Can shrink some coefficients exactly to zero.

L2
Ridge Regression  MAKE column value near 0 Exa 0.4 
Shrinks coefficients toward zero, usually without making them exactly zero.

L1+L2
ElasticNet Regression
Combines Lasso and Ridge penalties.

"""

#Step 2: Import Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split

from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

from sklearn.linear_model import (
    LinearRegression,
    Ridge,
    Lasso,
    ElasticNet
)

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

#Step 3: Create Dataset

X, y = make_regression(
    n_samples=200,
    n_features=8,
    n_informative=5,
    noise=20,
    random_state=42
)

columns = [
    'Area',
    'Bedrooms',
    'Bathrooms',
    'Age',
    'Location_Score',
    'Parking',
    'Garden',
    'Distance'
]

df = pd.DataFrame(X, columns=columns)
df['Price'] = y
print(df.head())

# Understanding:
# - 200 rows represent 200 houses.
# - 8 input features are used.
# - Price is the target variable.
# - Some features are informative, while others are less useful.


# Step 4: Separate Features and Target
X = df.drop('Price', axis=1)
y = df['Price']

#Step 5: Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training:", X_train.shape)
print("Testing:", X_test.shape)

#Step 6: Create Four Models
models = {
    'Linear Regression': make_pipeline(
        StandardScaler(),
        LinearRegression()
    ),

    'Ridge Regression': make_pipeline(
        StandardScaler(),
        Ridge(alpha=1.0)
    ),

    'Lasso Regression': make_pipeline(
        StandardScaler(),
        Lasso(alpha=1.0, max_iter=10000)
    ),
    
    # alpha = 1.0	Stronger regularization => make 0 of unneccessory feature

    'ElasticNet': make_pipeline(
        StandardScaler(),
        ElasticNet(
            alpha=1.0,
            l1_ratio=0.5,
            max_iter=10000
        )
    )
}

#Step 7: Train and Evaluate Models
results = []

predictions = {}

for name, model in models.items():

    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    predictions[name] = y_pred
    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)

    results.append({
        'Model': name,
        'MAE': mae,
        'MSE': mse,
        'RMSE': rmse,
        'R2 Score': r2
    })

result_df = pd.DataFrame(results)

print(result_df.round(3))


# Step 8: Visualize Model Comparison
plt.figure(figsize=(10, 5))

plt.bar(
    result_df['Model'],
    result_df['RMSE']
)

plt.xlabel("Regression Models")
plt.ylabel("RMSE")

plt.title("Regression Model Comparison")

plt.xticks(rotation=20)

plt.show()


#Step 9: Compare Coefficients
coefficient_df = pd.DataFrame({
    'Feature': X.columns
})

for name, model in models.items():

    regressor = model.named_steps[
        'linearregression'
    ] if name == 'Linear Regression' else (
        model.named_steps[
            'ridge' if name == 'Ridge Regression'
            else 'lasso' if name == 'Lasso Regression'
            else 'elasticnet'
        ]
    )

    coefficient_df[name] = regressor.coef_

print(coefficient_df.round(3))