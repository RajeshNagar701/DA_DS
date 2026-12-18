"""

Naive Bayes Classification
Problem statement: Predict whether a person is likely to have diabetes based on health-related numerical measurements.

For this demonstration, we will use the built-in Breast Cancer dataset? No — instead, we will use Scikit-learn's built-in diabetes 
classification data, which is not available as a classification dataset. We will therefore use the built-in Breast Cancer Wisconsin 
dataset to predict whether a tumor is benign or malignant using Gaussian Naive Bayes.

"""

#Step 1: Import Libraries 

import pandas as pd

from sklearn.datasets import load_breast_cancer    #The dataset contains 569 patient records and 30 medical features.
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)



# Important difference

# Built-in dataset	            Fake CSV dataset
# load_breast_cancer()	          pd.read_csv()
# data.data	                        X
# data.target	                    y
# data.feature_names	          X.columns

#Step 2: Load Dataset  # The dataset contains 569 patient records and 30 medical features.

cancer = load_breast_cancer()  # If you want to use the fake CSV dataset instead of Scikit-learn's built-in breast cancer dataset, replace:

X = pd.DataFrame(
    cancer.data,
    columns=cancer.feature_names
)
y = cancer.target

print(X.head())
print(cancer.target_names)

# Target classes:
# - 0 = Malignant
# - 1 = Benign
# This is a standard educational dataset, not a medical diagnostic tool.

#Step 3: Split Dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
print("Training:", X_train.shape)
print("Testing:", X_test.shape)

# Step 4: Create Gaussian Naive Bayes Model

nb_model = GaussianNB()

#Step 5: Train Model

nb_model.fit(X_train, y_train)
print("Naive Bayes Training Completed")

#Step 6: Make Predictions

y_pred = nb_model.predict(X_test)
print("Actual:", y_test.values[:10])
print("Predicted:", y_pred[:10])

# Step 7: Evaluate Model

accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    target_names=cancer.target_names
))

# Step 8: Predict a New Record

new_record = X_test.iloc[[0]]
prediction = nb_model.predict(new_record)
print(
    "Predicted Class:",
    cancer.target_names[prediction[0]]
)


