"""

1. What is a Loss Function?
A Loss Function is a mathematical function that measures how far a model's prediction is from the actual answer.

In simple words: It tells us how much mistake our neural network is making.

The loss function calculates the prediction error.
- Low loss = Predictions are closer to actual values.
- High loss = Predictions are farther from actual values.

Why Do We Need Loss Functions?
Loss functions help neural networks:

1. Measure prediction errors.
2. Understand how well a model performs during training.
3. Guide the backpropagation process.
4. Help optimizers update weights and biases.
5. Improve predictions over multiple training iterations.

Example:
- Actual result = 100
- Predicted result = 80
- Error = 20
The loss function measures this error, and the optimizer tries to reduce it.


3. Types of Loss Functions
Loss functions are mainly selected according to the problem type.


    1) Regression Loss

    Predicting numerical values

    MSE · MAE · Huber Loss
    
    2) Classification Loss

    Predicting categories

    Binary Crossentropy · Categorical Crossentropy


Comparison of Loss Functions

Loss Function	                Problem Type	            Usage

MSE	                            Regression	            Large errors penalized more
MAE	                            Regression	            Average absolute error
Huber	                        Regression	            Handles outliers better
Binary Crossentropy	            Binary classification	Two classes
Categorical Crossentropy	    Multiclass	            One-hot labels
Sparse Categorical Crossentropy	Multiclass	            Integer labels


Training process:
1. Input data enters the neural network.
2. Forward propagation generates predictions.
3. Loss function compares predictions with actual values.
4. Backpropagation calculates gradients.
5. Optimizer updates weights and biases.
6. Training repeats to reduce loss.

"""

# Practical: Loss Functions Using TensorFlow/Keras
# Let's implement different loss functions.


# Step 1: Import libraries

import tensorflow as tf


# Step 2: MSE

actual = [10, 20, 30]
predicted = [8, 18, 25]

mse = tf.keras.losses.MeanSquaredError()

print(mse(actual, predicted).numpy())   # Output : 11.0


# Step 3: MAE

mae = tf.keras.losses.MeanAbsoluteError()
print(mae(actual, predicted).numpy())   # Output: 3.0


# Step 4: Binary Crossentropy

bce = tf.keras.losses.BinaryCrossentropy()

actual = [1]
predicted = [0.8]

print(bce(actual, predicted).numpy())   # Output : 0.2231


# Step 5: Categorical Crossentropy

cce = tf.keras.losses.CategoricalCrossentropy()
actual = [[0, 1, 0]]
predicted = [[0.1, 0.8, 0.1]]
print(cce(actual, predicted).numpy())   # Output: 0.2231