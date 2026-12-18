"""

What is SVM?

SVM stands for Support Vector Machine.

It tries to find the best decision boundary (called a hyperplane) that separates different classes.

SVM is a supervised Machine Learning algorithm that finds a suitable decision boundary 
to separate different classes.
"""

# Step 2: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.preprocessing import StandardScaler

from sklearn.svm import SVC

from sklearn.pipeline import make_pipeline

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

# Display first 5 records
print(df.head())

#Step 4: Understand Dataset

# Dataset information
print(df.info())

# Dataset shape
print(df.shape)

# Check missing values
print(df.isnull().sum())

# Target distribution
print(df["target"].value_counts())


# Step 5: Separate Input and Output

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

print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)

#We use 80% data for training and 20% for testing.



# Step 7: Feature Scaling and Model Creation
# SVM is sensitive to feature scales.

# For example:
# - Mean radius may be around 10–30.
# - Area may be hundreds or thousands.
# Without scaling, features with larger numerical values can dominate distance and dot-product calculations.

# We use StandardScaler() to standardize features.

# Create SVM pipeline
model = make_pipeline(
    StandardScaler(),
    SVC(
        kernel="linear",  # poly , rbf
        C=1
    )
)

# kernel="linear" : A kernel determines the type of decision boundary SVM uses.
# C=1 : C is the regularization parameter. controls the trade-off between a wider margin and classification errors.

    # 1	Balanced setting
    # Remember:
    # - Small C → More regularization.
    # - Large C → Less regularization.


# Why use Pipeline?

# The pipeline:
# 1. Fits the scaler using training data.
# 2. Transforms the training data.
# 3. Trains the SVM model.
# 4. Applies the same learned scaling to test and new data.
# This prevents data leakage.

# Step 8: Train Model

model.fit(X_train, y_train)

print("SVM Model Trained Successfully!")

#Step 9: Make Predictions

y_pred = model.predict(X_test)

print("Actual Values:")
print(y_test.values[:10])

print("Predicted Values:")
print(y_pred[:10])

#Step 10: Evaluate Model
accuracy = accuracy_score(y_test, y_pred)

print("SVM Accuracy:", accuracy)

print("Accuracy Percentage:", accuracy * 100)

#The actual accuracy depends on the dataset split and model configuration.


# Step 11: Confusion Matrix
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

plt.title("SVM Confusion Matrix")

plt.show()



#Step 12: Classification Report

print(
    classification_report(
        y_test,
        y_pred,
        target_names=data.target_names
    )
)

# Understand these metrics:

# - Precision: How many predicted positive cases were actually positive?
# - Recall: How many actual positive cases were correctly identified?
# - F1-score: Harmonic mean of precision and recall.
# - Support: Number of actual records in each class.

# Scikit-learn treats class 1 (benign) as the positive class by default for binary metrics. 
# If evaluating malignant cases as positive, explicitly set pos_label=0 or use a suitable label ordering.