import matplotlib.pyplot as plt
import numpy as np


def grad_desc(x1, x2, y):
  m1 = m2 = b = 0
  iterations = 1000
  n = len(y)
  learning = 0.001

  for i in range(iterations):
    ypred = m1 * x1 + m2 * x2 + b

    m1d = -(2 / n) * np.sum(x1 * (y - ypred))
    m2d = -(2 / n) * np.sum(x2 * (y - ypred))
    bd = -(2 / n) * np.sum(y - ypred)

    m1 = m1 - learning * m1d
    m2 = m2 - learning * m2d
    b = b - learning * bd

  # Return the trained parameters so they can be used outside the function
  return m1, m2, b


def predict(x1_new, x2_new, m1, m2, b):
  return m1 * x1_new + m2 * x2_new + b


# 1. Training data
x1 = np.array([1, 4, 8, 12, 14])
x2 = np.array([2, 3, 5, 7, 9])
y = np.array([4, 9, 18, 25, 30])

# 2. Train the model and capture the learned weights
m1, m2, b = grad_desc(x1, x2, y)
print(f"Learned parameters -> m1: {m1:.4f}, m2: {m2:.4f}, b: {b:.4f}")

# 3. Predict for a single new data point (e.g., x1 = 10, x2 = 6)
single_pred = predict(10, 6, m1, m2, b)
print(f"Prediction for (x1=10, x2=6): {single_pred:.2f}")

# 4. Predict for multiple new data points at once using NumPy arrays
x1_test = np.array([5, 10, 16])
x2_test = np.array([4, 6, 10])
batch_preds = predict(x1_test, x2_test, m1, m2, b)
print("Batch predictions:", np.round(batch_preds, 2))