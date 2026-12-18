"""

In Part 1, we learned Step, Sigmoid, Tanh and ReLU.

In Part 2, we will learn five more activation functions used in modern Deep Learning.


1. Leaky ReLU
What is Leaky ReLU?

Leaky ReLU is an improved version of ReLU. It allows a small negative output instead of 
converting all negative values into zero.

    Why use Leaky ReLU?
- Helps reduce the Dying ReLU problem.
- Allows small gradients for negative inputs.
- Useful in deep neural networks.


2. ELU (Exponential Linear Unit)
What is ELU?

ELU is an activation function that produces linear positive outputs and smooth negative outputs.

Advantages:
- Produces smooth negative values.
- Can help reduce dead neurons.
- Negative outputs can help keep activations closer to zero-centered.


3. Softmax Activation Function
What is Softmax?

Softmax converts multiple output values into probabilities whose sum equals 1.

It is commonly used in multiclass classification.

Example:

Suppose we want to classify an image into three categories:
- Cat
- Dog
- Horse
Model outputs are converted into probabilities.

Real-life applications:
- Animal classification.
- Handwritten digit recognition.
- Image classification.
- Text classification.


4. Linear Activation Function
What is Linear Activation?

A linear activation function returns the input value without changing it (or multiplies it by a constant).

Where is it used?
Primarily in output layers for regression problems.

Example:
- House price prediction.
- Sales prediction.
- Temperature prediction.


5. Swish Activation Function
What is Swish?

Swish is a smooth activation function developed by Google researchers.
It combines input values with the Sigmoid function.

Advantages:
- Smooth and differentiable.
- Allows small negative outputs.
- Useful in some deep neural network architectures.

6. GELU (Gaussian Error Linear Unit)
What is GELU?

GELU is a smooth activation function widely used in Transformer-based architectures.
It is used in models such as BERT and GPT-style architectures.

Advantages:
- Smooth activation.
- Allows some negative values.
- Commonly used in Transformer architectures.

7. Comparison of All Activation Functions

Function	        Output Range	            Common Usage
Step	                0 or 1	                asic perceptron
Sigmoid	                0 to 1	               Binary classification
Tanh	                -1 to 1	                Some hidden layers
ReLU	            0 to infinity	            Hidden layers
Leaky ReLU	        Negative and positive	    Deep networks
ELU	                -α to infinity	            Deep networks
Softmax	                0 to 1	            Multiclass classification
Linear	                -∞ to +∞	            Regression
Swish	        Negative and positive	        Deep networks
GELU	        Negative and positive	        Transformers


8. Which Activation Function Should We Use?
This is an important industry concept.

Problem	                Hidden Layer	        Output Layer
Binary Classification	    ReLU	            Sigmoid
Multiclass Classification	ReLU	            Softmax
Regression	                ReLU	            Linear
Transformer Model	        GELU (commonly)	    Depends on task

Remember:
- ReLU → Common hidden layer choice.
- Sigmoid → Binary classification output.
- Softmax → Multiclass classification output.
- Linear → Regression output.
- GELU → Common Transformer activation.

"""

# 9. Practical: Compare Activation Functions Using Python
# Let's plot six activation functions together.

# Step 1: Import libraries

import numpy as np
import matplotlib.pyplot as plt

# Step 2: Define functions

x = np.linspace(-5, 5, 100)

relu = np.maximum(0, x)

leaky_relu = np.where(x > 0, x, 0.01*x)

elu = np.where(x > 0, x, np.exp(x)-1)

sigmoid = 1 / (1 + np.exp(-x))

swish = x * sigmoid

linear = x


# Step 3: Plot graphs

plt.figure(figsize=(12, 8))

plt.plot(x, relu, label="ReLU")
plt.plot(x, leaky_relu, label="Leaky ReLU")
plt.plot(x, elu, label="ELU")
plt.plot(x, sigmoid, label="Sigmoid")
plt.plot(x, swish, label="Swish")
plt.plot(x, linear, label="Linear")

plt.title("Activation Functions Comparison")
plt.xlabel("Input")
plt.ylabel("Output")

plt.legend()
plt.grid()

plt.show()

# Students can observe how each activation function transforms the same input values differently.

