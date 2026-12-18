"""
What is an Artificial Neuron?
An artificial neuron is the smallest processing unit of an Artificial Neural Network (ANN).
It receives inputs, multiplies them by weights, adds bias and produces an output.

Real-life example: 
    
    Predict whether a student will pass or fail based on:

Study hours
Attendance
Assignment marks


What are Inputs?
Inputs are the data provided to a neuron.
Example:
Feature             Input
Study Hours (X1)    5
Attendance (X2)     8
Assignment (X3)     7

Here, X1, X2 and X3 are input features.


What are Weights?
Weights determine how strongly each input influences the neuron's calculation.


Example:
Input               Weight          Importance
Study Hours         0.5                 High
Attendance          0.3                 Medium
Assignment          0.2                 Low

Remember:

Higher absolute weight generally means stronger influence.
Weights are initially assigned values.
During training, the model automatically adjusts weights to reduce prediction errors.

What is Bias?

Bias is an additional learnable value added to the weighted sum.
It helps a neuron adjust its output independently of the input values.
Example:

Weighted sum = 6

Bias = -2

Z=6+(-2)=4

Bias helps the model learn better decision boundaries.


Mathematical Formula of a Neuron

Z= X1W1 + X2W2 + X3W3 + (-B)
Output=f(Z)

Where:
X = Input
W = Weight
B = Bias
Z = Weighted sum
f = Activation function

"""

# Practical Using Python (NumPy)
# Step 1: Import NumPy

import numpy as np

#Step 2: Define inputs

inputs = np.array([5, 8, 7])

# Step 3: Define weights

weights = np.array([0.5, 0.3, 0.2])

#Step 4: Define bias

bias = -3

#Step 5: Calculate weighted sum

z = np.dot(inputs, weights) + bias

print("Weighted Sum:", z)  # Output:  Weighted Sum: 3.3



# Step 6: Apply activation function

if z >= 0:
    output = 1
else:
    output = 0

print("Prediction:", output)   # Output:   Prediction: 1
