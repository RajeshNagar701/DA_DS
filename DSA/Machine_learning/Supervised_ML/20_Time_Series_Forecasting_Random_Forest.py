"""
Python Practical – Sales Forecasting Using Random Forest
Problem Statement:

A retail company wants to predict future daily sales using historical sales information.

We will:
1. Create a sample dataset.
2. Extract date features.
3. Create lag features.
4. Create rolling features.
5. Split data chronologically.
6. Train a Random Forest model.
7. Predict sales.
8. Evaluate performance.
9. Forecast future sales.

"""

#Step 1: Import Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Step 2: Create Sample Dataset
# We will generate two years of daily sales data.
np.random.seed(42)

dates = pd.date_range(
    start="2024-01-01",
    periods=730,
    freq="D"
)
trend = np.arange(730) * 0.5

weekly_pattern = (
    30 * np.sin(2 * np.pi * np.arange(730) / 7)
)
yearly_pattern = (
    50 * np.sin(2 * np.pi * np.arange(730) / 365.25)
)
noise = np.random.normal(0, 15, 730)
sales = (
    500
    + trend
    + weekly_pattern
    + yearly_pattern
    + noise
)
df = pd.DataFrame({
    "Date": dates,
    "Sales": sales
})

print(df.head())

# Explanation:
# - Trend represents long-term growth.
# - Weekly pattern represents repeating weekly sales variation.
# - Yearly pattern represents a yearly seasonal pattern.
# - Noise represents random fluctuations.

# Step 3: Visualize Sales Data
plt.figure(figsize=(14, 5))

plt.plot(df["Date"], df["Sales"])

plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Sales")

plt.grid()
plt.show()

#Step 4: Extract Date Features
df["Year"] = df["Date"].dt.year

df["Month"] = df["Date"].dt.month

df["Day"] = df["Date"].dt.day

df["DayOfWeek"] = df["Date"].dt.dayofweek

df["Quarter"] = df["Date"].dt.quarter

df["IsWeekend"] = (
    df["DayOfWeek"] >= 5
).astype(int)

#Step 5: Create Lag Features
df["Lag_1"] = df["Sales"].shift(1)
df["Lag_2"] = df["Sales"].shift(2)
df["Lag_7"] = df["Sales"].shift(7)
df["Lag_14"] = df["Sales"].shift(14)

# Explanation:
# - Lag 1: Sales yesterday.
# - Lag 2: Sales two days ago.
# - Lag 7: Sales seven days ago.
# - Lag 14: Sales fourteen days ago.

# Step 6: Create Rolling Features
df["Rolling_Mean_7"] = (
    df["Sales"]
    .shift(1)
    .rolling(window=7)
    .mean()
)
df["Rolling_Mean_14"] = (
    df["Sales"]
    .shift(1)
    .rolling(window=14)
    .mean()
)
df["Rolling_Std_7"] = (
    df["Sales"]
    .shift(1)
    .rolling(window=7)
    .std()
)

print(df.head(20))


#Step 7: Remove Missing Values
# Lag and rolling features create missing values at the beginning of the dataset.

df = df.dropna()

print(df.isnull().sum())
print(df.shape)

# Step 8: Prepare X and y

features = [
    "Year",
    "Month",
    "Day",
    "DayOfWeek",
    "Quarter",
    "IsWeekend",
    "Lag_1",
    "Lag_2",
    "Lag_7",
    "Lag_14",
    "Rolling_Mean_7",
    "Rolling_Mean_14",
    "Rolling_Std_7"
]

X = df[features]
y = df["Sales"]

# Here:
# - X contains input features.
# - y contains the target sales value.

# Step 9: Split Training and Testing Data
# For time series, use chronological splitting.

split_index = int(len(df) * 0.80)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
#Do not use random train_test_split() for this forecasting example.


#Step 10: Train Random Forest Model

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)
model.fit(X_train, y_train)
print("Model Training Completed")

#Step 11: Make Predictions

y_pred = model.predict(X_test)
print("Actual Values:")
print(y_test.head())
print("Predicted Values:")
print(y_pred[:5])

#Step 12: Evaluate Model
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)


# Step 13: Visualize Actual vs Predicted
plt.figure(figsize=(14, 5))

plt.plot(
    y_test.index,
    y_test.values,
    label="Actual Sales"
)

plt.plot(
    y_test.index,
    y_pred,
    label="Predicted Sales"
)

plt.title("Actual vs Predicted Sales")

plt.xlabel("Records")
plt.ylabel("Sales")

plt.legend()
plt.grid()
plt.show()

# #Step 14: Feature Importance
# Which features contributed most to the Random Forest predictions?

importance = pd.DataFrame({
    "Feature": features,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print(importance)
plt.figure(figsize=(10, 6))
plt.barh(
    importance["Feature"],
    importance["Importance"]
)
plt.title("Feature Importance")
plt.gca().invert_yaxis()

plt.show()

# Teaching point: Feature importance shows how the model uses features for its predictions. 
# It does not prove that a feature causes sales to change.