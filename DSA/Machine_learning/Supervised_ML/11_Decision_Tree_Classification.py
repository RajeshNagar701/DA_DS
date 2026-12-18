

#Step 1: Install Libraries
# pip install numpy pandas matplotlib scikit-learn

#Step 2: Import Libraries

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.tree import (
    DecisionTreeClassifier,
    plot_tree
)

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

#Step 3: Load Dataset
cancer = load_breast_cancer()

X = pd.DataFrame(
    cancer.data,
    columns=cancer.feature_names
)

y = cancer.target

print(X.head())

print("Features:", X.shape)

print("Target Classes:", cancer.target_names)


#Step 4: Separate Features and Target
X = X

y = y

#Here, X contains the 30 numerical input features, while y contains the target class.


#Step 5: Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training Data:", X_train.shape)

print("Testing Data:", X_test.shape)


#Step 6: Create Decision Tree Model
model = DecisionTreeClassifier(
    criterion='gini',   
    max_depth=4,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42
)

# criterion  :        Method used to measure split quality
# max_depth  :        Maximum depth of the tree
# min_samples_split : Minimum records required to split a node
# min_samples_leaf :  Minimum records required in a leaf
# max_leaf_nodes  :   Maximum number of leaf nodes
# random_state   :    you get the same split every time,




#Step 7: Train Model
model.fit(X_train, y_train)

print("Decision Tree Training Completed")

# Step 8: Make Predictions
y_pred = model.predict(X_test)

print("Actual Values:")
print(y_test.values[:10])

print("Predicted Values:")
print(y_pred[:10])


#Step 9: Evaluate Model
accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy)

print("\nConfusion Matrix:")

print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=cancer.target_names
    )
)

#Step 10: Visualize Decision Tree
plt.figure(figsize=(22, 12))

plot_tree(
    model,
    feature_names=X.columns,
    class_names=cancer.target_names,
    filled=True,
    rounded=True,
    fontsize=8
)

plt.title("Decision Tree Classification")

plt.show()


#Step 11: Predict a New Record
new_record = X_test.iloc[[0]]

prediction = model.predict(new_record)

print(
    "Predicted Result:",
    cancer.target_names[prediction[0]]
)