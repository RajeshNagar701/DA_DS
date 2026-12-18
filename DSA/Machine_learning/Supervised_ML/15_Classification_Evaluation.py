"""
In Machine Learning, after training a classification model, we need to check how well it predicts the correct class.

For example, suppose we develop a model to predict whether an email is:

- Spam
- Not Spam

The model makes predictions, but how do we know whether those predictions are correct?

For this, we use Classification Evaluation Metrics.

Classification evaluation metrics help us measure the performance of a classification model.

Common evaluation metrics:

    1. Confusion Matrix
    2. Accuracy
    3. Precision
    4. Recall
    5. F1-Score
    6. Classification Report

Python Practical – Classification Evaluation Using Breast Cancer Dataset

"""

#Step 1: Import Libraries

import pandas as pd

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.preprocessing import StandardScaler

from sklearn.pipeline import make_pipeline

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

import matplotlib.pyplot as plt
import seaborn as sns


#Step 2: Load Dataset

data = load_breast_cancer()

X = pd.DataFrame(
    data.data,
    columns=data.feature_names
)

y = data.target
print(X.head())

print("Dataset Shape:", X.shape)


#Step 3: Split Dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training Data:", X_train.shape)
print("Testing Data:", X_test.shape)


#Step 4: Train Model

model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)

model.fit(X_train, y_train)

#Step 5: Make Predictions

y_pred = model.predict(X_test)

print("Actual Values:")
print(y_test[:10])

print("Predicted Values:")
print(y_pred[:10])

#Step 6: Calculate Accuracy

accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy * 100, "%")


# Step 7: Calculate Precision

precision = precision_score(y_test, y_pred)

print("Precision:", precision)

#Step 8: Calculate Recall

recall = recall_score(y_test, y_pred)

print("Recall:", recall)

#Step 9: Calculate F1-Score
f1 = f1_score(y_test, y_pred)

print("F1 Score:", f1)

#Step 10: Display Classification Report

print(classification_report(
    y_test,
    y_pred,
    target_names=data.target_names
))

#Step 11: Display Confusion Matrix

cm = confusion_matrix(y_test, y_pred)

print(cm)

plt.figure(figsize=(6, 4))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=data.target_names,
    yticklabels=data.target_names
)

plt.xlabel("Predicted Values")
plt.ylabel("Actual Values")

plt.title("Confusion Matrix")

plt.show()

