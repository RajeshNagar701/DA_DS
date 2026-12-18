"""
How Deep Learning Works

Deep Learning generally works in these steps:

1. Input Layer: Receives data (images, text, numbers).
2. Hidden Layers: Learn patterns and relationships.
3. Weights and Biases: Adjust the importance of information.
4. Activation Function: Adds non-linearity.
5. Output Layer: Produces prediction or classification.
6. Loss Function: Measures prediction error.
7. Backpropagation: Updates weights to reduce errors.

Artificial Neural Network (ANN)?
ANN is a computing model inspired by the human brain.
It contains interconnected artificial neurons.

Used for structured and numerical data.

simple neural network

"""


# Practical: Your First Deep Learning Program
# We will use Python and TensorFlow/Keras.

# Step 1: Install libraries
# pip install tensorflow numpy matplotlib

# Step 2: Import libraries

import tensorflow as tf
from tensorflow import keras
import numpy as np

# Step 3: Create a simple neural network

model = keras.Sequential([
    keras.layers.Dense(8, activation='relu',
                       input_shape=(1,)),
    keras.layers.Dense(1)
])

# Step 4: Compile model

model.compile(
    optimizer='adam',
    loss='mse'
)

# Step 5: Prepare training data

X = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([2, 4, 6, 8, 10], dtype=float)

# Step 6: Train model

model.fit(X, y, epochs=200, verbose=0)

# Step 7: Make prediction

prediction = model.predict(
    np.array([6.0])
)
print(prediction)

# Expected output: Approximately 12.
# This demonstrates how a neural network learns a simple relationship from training examples.