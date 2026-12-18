"""
What are Core ML Concepts?
Core Machine Learning Concepts are the basic principles used to understand how a machine learning model learns from data, identifies patterns, makes predictions and evaluates its performance.

In this session, we will understand:
- Dataset
- Features and Target     x & y
- Training and Testing Data    testing size =>  test_size=0.2, 20% 
- Model Training
- Prediction
- Overfitting and Underfitting
- Model Evaluation

"""


# Step 1: Install libraries

# pip install pandas numpy scikit-learn matplotlib


# Step 2: Import libraries
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

#Step 3: Create dataset
data = {
    'Study_Hours': [
        1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
        2, 3, 5, 7, 8, 4, 6, 9, 10, 1
    ],

    'Marks': [
        15, 20, 30, 40, 50, 60, 70, 80, 90, 95,
        22, 32, 52, 72, 82, 42, 62, 88, 98, 12
    ]
}

df = pd.DataFrame(data)

print(df)

# Step 4: Separate Features and Target
X = df[['Study_Hours']]
y = df['Marks']

# Step 5: Split Training and Testing Data

X_train, X_test, y_train, y_test = train_test_split(
    X, y,            # input & output of dataset
    test_size=0.2,   # 20% of dataSet for testing 
    random_state=42  # random_state=42, you get the same split every time,
                     # provided the input data and its order remain unchanged.
)

print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))

# Step 6: Train the Model by LinearRegression() algoritham 

model = LinearRegression()  

model.fit(X_train, y_train)   

print("Model Training Completed!")


# Step 7: Make Predictions
y_pred = model.predict(X_test)

print("Actual Marks:")
print(y_test.values)

print("Predicted Marks:")
print(y_pred)

# Step 8: Evaluate Model Performance
mae = mean_absolute_error(y_test, y_pred)

r2 = r2_score(y_test, y_pred)  

print("Mean Absolute Error:", mae) 

print("R2 Score:", r2)



#Step 9: Predict New Student Marks

new_student = pd.DataFrame({
    'Study_Hours': [7]
})

result = model.predict(new_student)
print("Predicted Marks:", result[0])