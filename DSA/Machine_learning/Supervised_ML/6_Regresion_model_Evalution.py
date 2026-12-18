"""

Why Do We Evaluate a Model?

To measure prediction accuracy.
To understand how much error the model makes.
To compare different regression models.
To identify underperforming models.
To check whether the model generalizes to new data.


MAE: When you want an easy-to-understand average error.
MSE: When large errors should receive a strong penalty.
RMSE: When you want error in the original unit but want to penalize large errors.
R²: When you want to understand how much variation the model explains.



Although the terms are often used interchangeably, there is a slight distinction:
• Loss Function. Measures the error for a single training example.
• Cost Function. Measures the average error across the entire training datase


"""

from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
import numpy as np



# Model 1 predictions
model1_pred = [100, 200, 300, 400, 500]

# Model 2 predictions
model2_pred = [110, 190, 310, 390, 510]

actual = [100, 200, 300, 400, 500]

# Model 1 Evaluation
print("Model 1 MAE:",
      mean_absolute_error(actual, model1_pred))

# Model 2 Evaluation
print("Model 2 MSE:",
      mean_squared_error(actual, model2_pred))

# RMSE
rmse = np.sqrt(mse)
print("RMSE:", rmse)


# R2 Score
r2 = r2_score(y_test, y_pred)
print("R2 Score:", r2)