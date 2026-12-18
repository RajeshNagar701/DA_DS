"""

Now we will learn how to evaluate a classification model using ROC Curve and AUC Score.

Suppose we develop a machine learning model to predict whether a customer will leave a company.

The model predicts:
- 0 = Customer will not leave.
- 1 = Customer will leave.


What is ROC Curve?
ROC stands for Receiver Operating Characteristic.

A ROC Curve is a graph used to evaluate the performance of a binary classification model 
at different classification thresholds.


What is AUC?

AUC stands for Area Under the Curve.

It calculates the area under the ROC curve.

AUC tells us how well the model can distinguish between positive and negative classes.

"""


#Step 1: Import Libraries

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    roc_curve,
    roc_auc_score,
    confusion_matrix,
    accuracy_score
)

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

print("Training:", X_train.shape)
print("Testing:", X_test.shape)

#Step 4: Train Logistic Regression Model
model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)

model.fit(X_train, y_train)

print("Model Training Completed")

#Step 5: Generate Probability Predictions
y_probability = model.predict_proba(X_test)[:, 1]

print("Predicted Probabilities:")
print(y_probability[:10])

# Explanation:
# predict_proba() returns the probability for each class.
# - First column = Probability of class 0.
# - Second column = Probability of class 1.
# [:, 1] selects the probability of class 1 (Benign).


# Step 6: Calculate ROC Values
fpr, tpr, thresholds = roc_curve(
    y_test,
    y_probability,
    pos_label=1
)

print("False Positive Rate:")
print(fpr)

print("True Positive Rate:")
print(tpr)

print("Thresholds:")
print(thresholds)

# Explanation:
# - fpr stores False Positive Rates.
# - tpr stores True Positive Rates.
# - thresholds stores the corresponding classification thresholds.


# Step 7: Calculate AUC Score

auc_score = roc_auc_score(
    y_test,
    y_probability
)

print("AUC Score:", auc_score)
#The score will be between 0 and 1 for a normal binary ROC-AUC evaluation.


# Step 8: Plot ROC Curve
plt.figure(figsize=(8, 6))

plt.plot(
    fpr,
    tpr,
    label=f"Logistic Regression (AUC = {auc_score:.2f})"
)

plt.plot(
    [0, 1],
    [0, 1],
    linestyle="--",
    label="Random Classifier"
)

plt.xlabel("False Positive Rate")

plt.ylabel("True Positive Rate")

plt.title("ROC Curve")

plt.legend()

plt.grid()

plt.show()

#How to interpret:
# - Curve closer to top-left = generally better.
# - Curve close to diagonal = near-random ranking.
# - Higher AUC = better ability to rank positive examples above negative examples.

#Step 9: Evaluate at Default Threshold
y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))

print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))
#Remember: predict() generally uses a 0.5 threshold for Logistic Regression.