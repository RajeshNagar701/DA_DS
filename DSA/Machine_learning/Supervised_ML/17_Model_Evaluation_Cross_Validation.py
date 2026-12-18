"""

What if our model performs well on one test dataset but poorly on another dataset?

This is where Cross-Validation becomes useful.

Cross-Validation is a technique used to evaluate how well a machine learning 
model performs on different subsets of data.

It helps us understand whether the model performs consistently or not.


The model's performance changes depending on the test data.
Cross-validation helps us evaluate the model across multiple splits 
instead of depending on just one split.


How does it work?
Divide the dataset into 5 folds.

In Round 1, use Fold 1 for testing and the remaining 4 folds for training.
In Round 2, use Fold 2 for testing and the remaining 4 folds for training.

Repeat until every fold has been used once for testing.

Calculate the average performance.


"""

#Compare Models Using Cross-Validation

#Step 1: Import Libraries
import pandas as pd
import numpy as np

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import (
    StratifiedKFold,
    cross_val_score
)

from sklearn.pipeline import make_pipeline

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

from sklearn.tree import DecisionTreeClassifier

from sklearn.ensemble import RandomForestClassifier


#Step 2: Load Dataset
data = load_breast_cancer()

X = pd.DataFrame(
    data.data,
    columns=data.feature_names
)

y = data.target

print(X.head())

print("Dataset Shape:", X.shape)


#Step 3: Define Models

models = {

    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=10000)
    ),

    "Decision Tree": DecisionTreeClassifier(
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )
}


#Step 4: Define Cross-Validation
cv = StratifiedKFold(
    n_splits=5,  # Divide the dataset into 5 equal folds.
    shuffle=True, # Randomly shuffles the dataset before dividing it into folds.
    random_state=42  # Ensures the same random shuffling every time
)

#Step 5: Evaluate All Models
results = []

for name, model in models.items():

    scores = cross_val_score(
        model,
        X,
        y,
        cv=cv,
        scoring="accuracy"
    )

    results.append({
        "Model": name,
        "Mean Accuracy": scores.mean(),
        "Std Deviation": scores.std()
    })

    print("\nModel:", name)
    print("Fold Scores:", scores)
    print("Average Accuracy:", scores.mean())
    print("Standard Deviation:", scores.std())
    
    
    #Step 6: Display Comparison Table
    results_df = pd.DataFrame(results)

print(results_df)

print("\nBest Model:")
print(
    results_df.loc[
        results_df["Mean Accuracy"].idxmax()
    ]
)

#Step 7: Visualize Results

import matplotlib.pyplot as plt

plt.figure(figsize=(9, 5))

plt.bar(
    results_df["Model"],
    results_df["Mean Accuracy"]
)

plt.xlabel("Machine Learning Models")

plt.ylabel("Mean Cross-Validation Accuracy")

plt.title("Model Comparison Using Cross-Validation")

plt.ylim(0, 1)

plt.xticks(rotation=15)

plt.show()



# Example output format:
# Model	Mean Accuracy	Std Deviation
# Logistic Regression	Calculated	Calculated
# Decision Tree	Calculated	Calculated
# Random Forest	Calculated	Calculated