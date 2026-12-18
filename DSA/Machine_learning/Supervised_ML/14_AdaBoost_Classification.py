"""
2. What is Boosting?
Boosting is an Ensemble Learning technique that 
    combines multiple weak learners to create a strong predictive model.

A weak learner is a model that performs only slightly better than random guessing on a particular learning task.

Boosting trains models sequentially. 
    Each new model tries to improve on the mistakes or errors made by the previous models.


What is AdaBoost?
AdaBoost stands for Adaptive Boosting.

It is an ensemble Machine Learning algorithm that combines multiple weak learners to create a strong learner.

AdaBoost gives more importance (weight) to training records that previous learners classified incorrectly.

A common weak learner used in AdaBoost is a Decision Tree with only one split, called a Decision Stump.

"""


#Step 2: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.ensemble import AdaBoostClassifier

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

#Step 3: Load Dataset

# Load dataset
data = load_breast_cancer()

# Create DataFrame
df = pd.DataFrame(
    data.data,
    columns=data.feature_names
)

# Add target column
df["target"] = data.target

# Display first five records
print(df.head())


#Step 4: Understand Dataset
print("Dataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nTarget Distribution:")
print(df["target"].value_counts())


#Step 5: Separate Input and Output
# Independent variables
X = df.drop("target", axis=1)

# Dependent variable
y = df["target"]

#Step 6: Split Dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training Data:", X_train.shape)
print("Testing Data:", X_test.shape)


#Step 7: Create AdaBoost Model
model = AdaBoostClassifier(
    n_estimators=100,
    learning_rate=0.5,
    random_state=42
)
# Explanation:
# - n_estimators=100: Uses 100 boosting learners.
# - learning_rate=0.5: Controls the contribution of each learner.
# - random_state=42: Helps reproduce the experiment.


# Step 8: Train Model

model.fit(X_train, y_train)

print("AdaBoost Model Trained Successfully!")


#Step 9: Make Predictions
y_pred = model.predict(X_test)

print("Actual Values:")
print(y_test.values[:10])

print("Predicted Values:")
print(y_pred[:10])

#Step 10: Calculate Accuracy

accuracy = accuracy_score(y_test, y_pred)

print("AdaBoost Accuracy:", accuracy)

print("Accuracy Percentage:", accuracy * 100)


#Step 11: Confusion Matrix
cm = confusion_matrix(y_test, y_pred)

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

plt.title("AdaBoost Confusion Matrix")

plt.show()


#Step 12: Classification Report
print(
    classification_report(
        y_test,
        y_pred,
        target_names=data.target_names
    )
)