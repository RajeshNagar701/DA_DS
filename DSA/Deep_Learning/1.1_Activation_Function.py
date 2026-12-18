"""

What is an Activation Function?
An activation function is a mathematical function used in a neural network to 
transform the weighted sum of inputs into an output.

Why do we need activation functions?
1. Introduce non-linearity into neural networks.
2. Help networks learn complex patterns.
3. Control neuron outputs.
4. Help solve classification and prediction problems.

Types of Activation Functions

In this session, we will learn four basic activation functions.

1. Step Function
2. Sigmoid Function
3. Tanh Function
4. ReLU Function


When Should We Use Which Function?
Situation	                        Activation
Basic binary threshold	            Step
Binary classification output	    Sigmoid
Zero-centered output	            Tanh
Hidden layers in ANN/CNN	        ReLU

Important industry concept:

A typical binary classification neural network uses:
- Hidden layers → ReLU
- Output layer → Sigmoid


"""

# Practical: Compare All Four Functions Using Python
# Step 1: Import libraries

import numpy as np
import matplotlib.pyplot as plt


# Step 2: Define activation functions

def step(x):
    return np.where(x >= 0, 1, 0)

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def tanh(x):
    return np.tanh(x)

def relu(x):
    return np.maximum(0, x)

# Step 3: Generate input values

x = np.linspace(-5, 5, 100)


# Step 4: Plot activation functions

plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.plot(x, step(x))
plt.title("Step Function")
plt.grid()

plt.subplot(2, 2, 2)
plt.plot(x, sigmoid(x))
plt.title("Sigmoid Function")
plt.grid()

plt.subplot(2, 2, 3)
plt.plot(x, tanh(x))
plt.title("Tanh Function")
plt.grid()

plt.subplot(2, 2, 4)
plt.plot(x, relu(x))
plt.title("ReLU Function")
plt.grid()

plt.tight_layout()
plt.show()



