"""
Introduction to Hyperparameter Tuning
In Machine Learning, after selecting an algorithm and training a model, 
we need to improve its performance.

But how can we improve a model?

One way is to adjust its settings before training.

These settings are called Hyperparameters.

Hyperparameter Tuning is the process of finding the best combination of hyperparameter values to improve model performance.
Real-world example
Suppose we train a Decision Tree model to predict whether a customer will purchase a product.

We can control:
- max_depth
- min_samples_split
- min_samples_leaf
- criterion

Hyperparameters are settings selected before or during the model training process. 
They control how the model learns.

Examples:
- Learning rate
- Number of trees
- Maximum tree depth
- Number of neighbors
- Regularization strength

Why is Hyperparameter Tuning Important?

Suppose we train a Decision Tree without controlling its depth.
The tree may become very large and memorize training data.

This can cause overfitting.

Hyperparameter tuning helps us:
1. Improve model performance.
2. Reduce overfitting.
3. Reduce underfitting.
4. Improve generalization.
5. Find suitable model complexity.
6. Compare different model configurations.


Types of Hyperparameter Tuning

Common methods:
1. Manual Hyperparameter Tuning
2. Grid Search CV  (Important)
3. Randomized Search CV
4. Bayesian Optimization

"""


# Python Practical – GridSearchCV
# Step 1: Import Libraries

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import (
    train_test_split,
    GridSearchCV,
    StratifiedKFold
)

from sklearn.tree import DecisionTreeClassifier

#Step 2: Load Dataset
data = load_breast_cancer()

X = data.data
y = data.target

#Step 3: Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Step 4: Create Model
model = DecisionTreeClassifier(
    random_state=42
)

#Step 5: Define Hyperparameters
param_grid = {
    "max_depth": [2, 3, 5, 7, 10],

    "criterion": ["gini", "entropy"],

    "min_samples_split": [2, 5, 10],

    "min_samples_leaf": [1, 2, 4]
}

#Step 6: Apply GridSearchCV
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

grid_search = GridSearchCV(
    estimator=model,
    param_grid=param_grid,
    cv=cv,
    scoring="accuracy",
    n_jobs=-1,
    verbose=1
)

grid_search.fit(X_train, y_train)

#Step 7: Find Best Parameters
print("Best Parameters:")

print(grid_search.best_params_)

#Step 8: Find Best Cross-Validation Score
print("Best CV Accuracy:")

print(grid_search.best_score_)


#Step 9: Get Best Model
best_model = grid_search.best_estimator_

print(best_model)

#Step 10: Evaluate on Test Dataset
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

y_pred = best_model.predict(X_test)

print("Test Accuracy:")

print(accuracy_score(y_test, y_pred))

print("\nConfusion Matrix:")

print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")

print(classification_report(y_test, y_pred))


# Important GridSearchCV Attributes
# Attribute	        Meaning

# best_params_	    Best hyperparameter combination
# best_score_	    Best mean cross-validation score
# best_estimator_	Best fitted model
# cv_results_	    Results of all parameter combinations
# n_splits_	        Number of cross-validation splits

# Algorithm	            Hyperparameter	                Purpose

# KNN	                n_neighbors	                Number of nearest neighbors
# Decision Tree	        max_depth	                Maximum tree depth
# Random Forest	        n_estimators	            Number of trees
# Random Forest	        max_features	            Features considered for each split
# SVM	                        C	                    Regularization strength
# SVM	                        kernel	                Type of decision boundary
# Logistic Regression	        C	                    Inverse regularization strength
# AdaBoost	            n_estimators	            Number of weak learners
# AdaBoost	            learning_rate	            Contribution of each learner
# Gradient Boosting	    learning_rate	            Contribution of each boosting stage
