"""
Time Series Analysis: Introduction & ARIMA

Time Series Analysis is a statistical technique used to analyze data collected 
over a period of time and identify patterns to predict future values.

In simple words:

Time series analysis means studying past data based on time to predict 
what may happen in the future.

Real-world examples

Stock Market Prediction
Predict future stock prices using historical stock data.

Weather Forecasting
Predict future temperature and rainfall.


Components of Time Series
A time series generally contains four components.


A. Trend
Trend represents the long-term upward or downward movement in data.

B. Seasonality
Seasonality represents a pattern that repeats at fixed intervals.

C. Cyclic Pattern
Cyclic patterns are long-term rises and falls without a fixed, consistent repetition period.

D. Noise (Random Variation)
Noise represents unpredictable fluctuations that cannot be explained by the other components.


What is ARIMA?
ARIMA stands for:

A – AutoRegressive : AR uses previous observations to predict the current value.
I – Integrated : Integrated means differencing the data to make it stationary.
MA – Moving Average : MA uses previous forecast errors to predict the current value.

"""

# Python Practical – Sales Forecasting Using ARIMA

# Problem Statement:
# A retail company has recorded monthly sales for several years. We want to 
# analyze historical sales and forecast sales for the next six months.


#Step 1: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.stattools import adfuller
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

from sklearn.metrics import mean_absolute_error, mean_squared_error


# Step 2: Create Sample Time Series Dataset
# For this first practical, we will create synthetic monthly sales data

dates = pd.date_range(
    start="2022-01-01",
    periods=48,
    freq="MS"
)

np.random.seed(42)
sales = (
    1000
    + np.arange(48) * 15
    + np.random.normal(0, 50, 48)
)
df = pd.DataFrame({
    "Date": dates,
    "Sales": sales
})
df.set_index("Date", inplace=True)
print(df.head())

# Explanation:
# - date_range() creates monthly dates.
# - periods=48 creates four years of data.
# - freq="MS" means month start.
# - np.arange(48) * 15 creates an upward trend.
# - Random noise makes the dataset more realistic for demonstration.



# Step 3: Visualize Sales Data

plt.figure(figsize=(12, 5))

plt.plot(
    df.index,
    df["Sales"],
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Date")
plt.ylabel("Sales")

plt.grid()
plt.show()

#Students should observe whether sales are increasing, decreasing, or fluctuating.

# Step 4: Check Stationarity Using ADF
result = adfuller(df["Sales"])

print("ADF Statistic:", result[0])
print("P-value:", result[1])

if result[1] < 0.05:
    print("Stationary Data")
else:
    print("Non-Stationary Data")
    
#Since this sample data contains an upward trend, it will generally be non-stationary.

#Step 5: Apply Differencing
df["Sales_Diff"] = df["Sales"].diff()

df["Sales_Diff"].dropna().plot(
    figsize=(12, 5),
    title="First Differenced Sales"
)

plt.grid()
plt.show()

#Now check stationarity again:

result = adfuller(df["Sales_Diff"].dropna())

print("ADF Statistic:", result[0])
print("P-value:", result[1])


#Step 6: Plot ACF and PACF
fig, axes = plt.subplots(1, 2, figsize=(14, 4))

plot_acf(
    df["Sales_Diff"].dropna(),
    lags=15,
    ax=axes[0]
)

plot_pacf(
    df["Sales_Diff"].dropna(),
    lags=15,
    method="ywm",
    ax=axes[1]
)

axes[0].set_title("ACF")
axes[1].set_title("PACF")

plt.tight_layout()
plt.show()
#Students should observe the significant lags and discuss possible values of p and q.

# Step 7: Split Training and Testing Data
# For time series, do not randomly shuffle the observations.

train = df["Sales"].iloc[:-6]
test = df["Sales"].iloc[-6:]

print("Training Records:", len(train))
print("Testing Records:", len(test))

#Step 8: Train ARIMA Model
# For demonstration, we will use ARIMA(1,1,1).

model = ARIMA(
    train,
    order=(1, 1, 1)
)

model_fit = model.fit()
print(model_fit.summary())


#Step 9: Make Predictions
forecast = model_fit.forecast(
    steps=len(test)
)
print("Predicted Sales:")
print(forecast)

#Step 10: Compare Actual vs Predicted
plt.figure(figsize=(12, 5))

plt.plot(train.index, train, label="Training Data")
plt.plot(test.index, test, label="Actual Sales")
plt.plot(test.index, forecast, label="Predicted Sales")

plt.title("ARIMA Sales Forecast")
plt.xlabel("Date")
plt.ylabel("Sales")

plt.legend()
plt.grid()
plt.show()

#Step 11: Evaluate the Model
mae = mean_absolute_error(test, forecast)

mse = mean_squared_error(test, forecast)

rmse = np.sqrt(mse)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)


# Metric	Meaning
# MAE	    Average absolute prediction error
# MSE	    Average squared prediction error
# RMSE	Square root of average squared error

# Lower values generally indicate better forecasting performance when comparing 
# models on the same target scale and test period.


# Step 12: Forecast Next 6 Months
# After evaluating the model, train a final model using all available observations 
# and forecast the next six months.

final_model = ARIMA(
    df["Sales"],
    order=(1, 1, 1)
)

final_fit = final_model.fit()

future_forecast = final_fit.forecast(steps=6)

future_dates = pd.date_range(
    start=df.index[-1] + pd.offsets.MonthBegin(1),
    periods=6,
    freq="MS"
)

forecast_df = pd.DataFrame({
    "Date": future_dates,
    "Predicted_Sales": future_forecast.values
})

print(forecast_df)

