"""
What is Random Forest?
Random Forest is a supervised Machine Learning algorithm used for classification and regression.

It creates multiple Decision Trees and combines their predictions to produce a final result.

In classification, the final prediction is generally selected using majority voting.
Simple Example
Suppose we want to predict whether a customer will purchase a product.

We create five Decision Trees:

The Random Forest model predicts that the customer will purchase the product.

"""

#Step 2: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)


#Step 3: Load Dataset
# Load breast cancer dataset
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


#Step 5: Separate Input and Output
# Independent variables
X = df.drop("target", axis=1)

# Dependent variable
y = df["target"]

# Explanation:
# - X contains input features.
# - y contains the target we want to predict.


# Step 6: Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)
# Explanation:
# - 80% data is used for training.
# - 20% data is used for testing.
# - stratify=y maintains the class proportions in both sets.


#Step 7: Create Random Forest Model
model = RandomForestClassifier(
    n_estimators=100, # how many tree
    max_depth=5,
    random_state=42
)
# Explanation:
# - n_estimators=100: Creates 100 Decision Trees.
# - max_depth=5: Limits each tree's depth.
# - random_state=42: Makes the experiment reproducible.


#Step 8: Train Model
model.fit(X_train, y_train)

print("Random Forest Model Trained Successfully!")


# Step 9: Make Predictions
y_pred = model.predict(X_test)

print("Actual Values:")
print(y_test.values[:10])

print("Predicted Values:")
print(y_pred[:10])


# Step 10: Evaluate Model  : The accuracy depends on the dataset and train-test split.
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)
print("Accuracy Percentage:", accuracy * 100)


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

plt.title("Random Forest Confusion Matrix")

plt.show()



#Step 12: Classification Report
print(classification_report(
    y_test,
    y_pred,
    target_names=data.target_names
))