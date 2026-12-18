"""
What is KNN?
KNN stands for K-Nearest Neighbors.

KNN is a supervised machine learning algorithm used for classification and regression.

In simple words:

KNN predicts the class of a new data point by checking the classes of its nearest neighboring data points.

Real-world example:

Suppose a bank wants to classify a new customer as:
- Low Risk
- High Risk
KNN checks the most similar existing customers and predicts the class based on their majority vote.

4. How Does KNN Work?

KNN follows these steps:
1. Store the training dataset.
2. Receive a new data point.
3. Calculate the distance between the new point and training points.
4. Select the K nearest neighbors.
5. Check their classes.
6. Predict the majority class.


Euclidean Distance
KNN commonly uses Euclidean Distance to calculate the distance between two points.
Formula:

d=(x2-x1)2+(y2-y1)2


"""

# Practical 1: KNN Classification
# Problem statement: Predict whether a customer will purchase a product based on age and salary.


#Step 2: Import Libraries

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)


#Step 3: Create Dataset
data = {
    'Age': [
        22, 25, 28, 30, 35,
        40, 45, 48, 50, 55,
        23, 27, 32, 38, 42,
        46, 52, 58, 60, 33
    ],

    'Salary': [
        20000, 25000, 30000, 35000, 40000,
        45000, 50000, 55000, 60000, 65000,
        22000, 28000, 32000, 42000, 48000,
        53000, 62000, 68000, 75000, 37000
    ],

    'Purchased': [
        0, 0, 0, 0, 0,
        1, 1, 1, 1, 1,
        0, 0, 0, 1, 1,
        1, 1, 1, 1, 0
    ]
}

df = pd.DataFrame(data)

print(df.head())

# Here:
# - Age = Customer age.
# - Salary = Customer salary.
# - Purchased = 0 means No, 1 means Yes.


#Step 4: Separate Features and Target

X = df[['Age', 'Salary']]

y = df['Purchased']


#Step 5: Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

print("Training:", X_train.shape)
print("Testing:", X_test.shape)

#Step 6: Create KNN Model
knn_model = make_pipeline(
    StandardScaler(),
    KNeighborsClassifier(n_neighbors=3) # find 3 near neighbors 
)

#Step 7: Train Model
knn_model.fit(X_train, y_train)

print("KNN Model Training Completed")

#Step 8: Make Predictions
y_pred = knn_model.predict(X_test)

print("Actual:", y_test.values)
print("Predicted:", y_pred)

#Step 9: Evaluate Model
accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))


#Step 10: Predict a New Customer
new_customer = pd.DataFrame({
    'Age': [29],
    'Salary': [35000]
})

prediction = knn_model.predict(new_customer)

if prediction[0] == 1:
    print("Customer Will Purchase")
else:
    print("Customer Will Not Purchase")
    
# Classroom discussion: What happens if we change n_neighbors=3 to n_neighbors=5 or n_neighbors=7? 
# Compare the test accuracy and discuss why the result changes.


