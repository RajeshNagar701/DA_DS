"""

What is Forward Propagation?
Forward Propagation is the process of passing input data through a neural network, 
calculating outputs at each layer and generating a final prediction.

In simple words: Data enters the neural network, travels from the input layer through hidden 
layers and finally reaches the output layer.

Example: Predict whether a student will pass or fail based on study hours and attendance.


2. Why Do We Need Forward Propagation?
Forward Propagation helps us:
1. Process input data.
2. Calculate weighted sums.
3. Apply activation functions.
4. Generate predictions.
5. Calculate loss by comparing predictions with actual results.
Important: Forward propagation generates predictions. 
Backpropagation calculates gradients to improve the model.

Layer	                     Purpose
Input Layer	            Receives input features
Hidden Layer	        Learns patterns
Output Layer	        Produces prediction

Example:
- Input 1 = Study Hours
- Input 2 = Attendance
- Hidden Layer = Processes information
- Output = Pass or Fail


# 7. Complete Forward Propagation Flow
# Remember this sequence:
# 1. Input data.
# 2. Multiply inputs by weights.
# 3. Add bias.
# 4. Apply activation function.
# 5. Pass results to the next layer.

"""

# Practical 1: Implement Forward Propagation Using NumPy
# Now let's perform the same calculation using Python.

# Step 1: Import NumPy

import numpy as np

# Step 2: Define input values

X = np.array([5, 8])


# Step 3: Define hidden layer weights and biases

W1 = np.array([
    [0.5, 0.3],
    [0.4, 0.6]
])
b1 = np.array([-2, -3])

# Step 4: Calculate hidden layer output

Z1 = np.dot(X, W1) + b1
A1 = np.maximum(0, Z1)
print("Hidden Layer:", A1)  # Hidden Layer: [3.7 3.3]

# Step 5: Define output layer weights and bias

W2 = np.array([0.7, 0.8])
b2 = -4

# Step 6: Calculate output layer

Z2 = np.dot(A1, W2) + b2
prediction = 1 / (1 + np.exp(-Z2))
print("Final Prediction:", prediction) # Final Prediction: 0.7738


# Step 7: Convert probability into Pass/Fail

if prediction >= 0.5:
    print("Student Result: PASS")
else:
    print("Student Result: FAIL")   # Student Result: PASS
    
