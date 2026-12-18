"""

What is Logistic Regression?
Logistic Regression is a supervised machine learning algorithm used to solve classification problems.

It predicts the probability that a given data point belongs to a particular class.

Although its name contains Regression, it is primarily used for classification.

Examples:
- Email → Spam or Not Spam
- Student → Pass or Fail
- Customer → Will Buy or Will Not Buy
- Patient → Disease or No Disease
- Loan → Approved or Rejected


Linear Regression           vs          Logistic Regression

Predicts continuous values	            Predicts class probabilities
Used for regression	                    Used for classification
Output can be any numerical value	    Output is between 0 and 1
Example: House price	                Example: Spam detection
Uses a straight-line model	            Uses a sigmoid function


Types of Logistic Regression

There are three common types:

1. Binary Logistic Regression: Two classes, e.g. Pass/Fail.
2. Multinomial Logistic Regression: Three or more unordered classes, e.g. Red/Blue/Green.
3. Ordinal Logistic Regression: Three or more ordered classes, e.g. Poor/Average/Good/Excellent.

"""

#Step 1: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

#Step 2: Create Dataset
data = {
    'Study_Hours': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Result': [0, 0, 0, 0, 1, 1, 1, 1, 1, 1]
}

df = pd.DataFrame(data)

print(df)

# Here:
# - 0 = Fail
# - 1 = Pass


#Step 3: Separate Independent and Dependent Variables
X = df[['Study_Hours']]
y = df['Result']
# - X = Independent variable (Study Hours)
# - y = Dependent variable (Result)


#Step 4: Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,      # 20% test data
    random_state=42,    # same value in in evert time 
    stratify=y          # Maintains class distribution. perfect ratio 80:20 
)

#Step 5: Create and Train Model
model = LogisticRegression()
model.fit(X_train, y_train)

#Step 6: Make Predictions
y_pred = model.predict(X_test)

print("Actual:", y_test.values)

print("Predicted:", y_pred)

#Step 7: Check Accuracy
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

#Step 8: Predict New Student Result

new_student = pd.DataFrame({
    'Study_Hours': [4.5]
})

prediction = model.predict(new_student)

probability = model.predict_proba(new_student)

print("Prediction:", prediction[0])

print("Probability:", probability)

# Interpretation:
# - 0 means Fail.
# - 1 means Pass.
# - predict_proba() returns probabilities for both classes.

#7. Visualize Logistic Regression


plt.scatter(
    df['Study_Hours'],
    df['Result'],
    color='blue',
    label='Actual Data'
)

X_range = pd.DataFrame({
    'Study_Hours': np.linspace(0, 11, 100)
})

probabilities = model.predict_proba(X_range)[:, 1]

plt.plot(
    X_range['Study_Hours'],
    probabilities,
    color='red',
    label='Logistic Regression'
)

plt.axhline(y=0.5, linestyle='--', label='Threshold')

plt.xlabel('Study Hours')
plt.ylabel('Probability of Passing')

plt.title('Logistic Regression - Student Pass/Fail')

plt.legend()
plt.show()