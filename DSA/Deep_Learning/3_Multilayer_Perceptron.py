"""
What is Multilayer Perceptron (MLP)?
MLP is an artificial neural network containing multiple layers of neurons.

It consists of:
1. Input Layer
2. One or more Hidden Layers
3. Output Layer

Example applications:
- House price prediction.
- Student result prediction.
- Customer churn prediction.
- Disease classification.
- Sales forecasting.

MLP training process:
1. Input: Provide training data.
2. Forward Propagation: Pass data through hidden layers.
3. Prediction: Generate output.
4. Loss Calculation: Compare predicted and actual output.
5. Backpropagation: Calculate gradients.
6. Weight Update: Update weights using an optimizer.
7. Repeat: Continue for multiple epochs.

"""

# Build MLP Using TensorFlow/Keras
# Step 1: Install libraries
# pip install tensorflow numpy scikit-learn

# Step 2: Import libraries

import tensorflow as tf
from tensorflow import keras
import numpy as np

# Step 3: Create XOR dataset

X = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])

y = np.array([0, 1, 1, 0])


# Step 4: Create MLP model

model = keras.Sequential([
    keras.layers.Input(shape=(2,)),

    keras.layers.Dense(8, activation='relu'),

    keras.layers.Dense(4, activation='relu'),

    keras.layers.Dense(1, activation='sigmoid')
])


# Step 5: Compile model

model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# Step 6: Train model

model.fit(
    X, y,
    epochs=1000,
    verbose=0
)

# Step 7: Predict XOR output

predictions = model.predict(X)

for i in range(len(X)):
    print(
        X[i],
        round(float(predictions[i][0]))
    )
    
# Note: Neural network training involves randomness, so exact predictions can vary. 
# Increase epochs or tune the model if necessary.