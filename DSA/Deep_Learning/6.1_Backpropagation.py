"""
What is Backpropagation?
Backpropagation is an algorithm used to train neural networks. It calculates how much each weight and bias contributes to the prediction error and calculates the gradients needed to improve the model.

In simple words:
1. Neural network makes a prediction.
2. Loss function calculates the error.
3. Backpropagation calculates gradients.
4. Gradient Descent updates weights and biases.
5. The process repeats until the error becomes smaller.

Forward Propagation vs Backpropagation
Forward Propagation	        Backpropagation
Moves input to output	    Moves error information backward
Calculates prediction	    Calculates gradients
Uses weights and biases	    Uses derivatives and chain rule
Calculates loss at output	Calculates how parameters affect loss

Remember:
- Forward propagation = Prediction.
- Backpropagation = Gradient calculation.
- Gradient Descent = Weight update.

Complete Backpropagation Flow

Step	Process
1	    Give input data
2	    Calculate hidden layer output
3	    Calculate final prediction
4	    Calculate loss
5	    Calculate output gradients
6	    Calculate hidden layer gradients
7	    Update weights and biases
8	    Repeat for more training iterations



"""

# Python Practical – Backpropagation from Scratch
# Let's implement the same neural network using NumPy.

import numpy as np

# Input and actual output
X = np.array([[5, 8]])
Y = np.array([[1]])

# Initial weights and biases
W1 = np.array([[0.5, 0.3],
               [0.4, 0.6]])
b1 = np.array([[-2, -3]])

W2 = np.array([[0.7],
               [0.8]])
b2 = np.array([[-4]])

lr = 0.1

# Sigmoid function
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

# Step 1: Forward propagation
Z1 = X @ W1 + b1
A1 = np.maximum(0, Z1)

Z2 = A1 @ W2 + b2
A2 = sigmoid(Z2)

# Step 2: Calculate binary cross entropy
loss = -(Y * np.log(A2) +
         (1-Y) * np.log(1-A2))

# Step 3: Output layer gradients
dZ2 = A2 - Y

dW2 = A1.T @ dZ2
db2 = dZ2

# Step 4: Hidden layer gradients
dA1 = dZ2 @ W2.T

dZ1 = dA1 * (Z1 > 0)

dW1 = X.T @ dZ1
db1 = dZ1

# Step 5: Update all weights and biases
W2 = W2 - lr * dW2
b2 = b2 - lr * db2

W1 = W1 - lr * dW1
b1 = b1 - lr * db1

print("Prediction:", A2)
print("Loss:", loss)
print("Updated W1:\n", W1)
print("Updated W2:\n", W2)
print("Updated b1:\n", b1)
print("Updated b2:\n", b2)



# - What does this code teach?
# - X @ W1 + b1: Hidden layer calculation.
# - sigmoid(): Output prediction.
# - dZ2: Output error signal.
# - dW2: Output weight gradients.
# - dW1: Hidden weight gradients.
# - W = W - lr * dW: Weight update.

