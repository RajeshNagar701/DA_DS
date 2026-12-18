"""

Backpropagation Using TensorFlow

In real projects, we generally do not calculate every gradient manually. 
TensorFlow can automatically calculate gradients using GradientTape.

"""

import tensorflow as tf

# Input data
X = tf.constant([[5.0, 8.0]])
Y = tf.constant([[1.0]])

# Create model
model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(2,)),
    tf.keras.layers.Dense(2, activation="relu"),
    tf.keras.layers.Dense(1, activation="sigmoid")
])

# Optimizer and loss
optimizer = tf.keras.optimizers.SGD(learning_rate=0.1)
loss_fn = tf.keras.losses.BinaryCrossentropy()

# Forward + Backward propagation
with tf.GradientTape() as tape:
    prediction = model(X)
    loss = loss_fn(Y, prediction)

# Calculate gradients
gradients = tape.gradient(
    loss, model.trainable_variables
)

# Update weights
optimizer.apply_gradients(
    zip(gradients, model.trainable_variables)
)

print("Prediction:", prediction.numpy())
print("Loss:", loss.numpy())

# Key point: GradientTape automatically calculates gradients, while the optimizer applies the updates.