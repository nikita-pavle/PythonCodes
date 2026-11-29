import matplotlib.pyplot as plt
import numpy as np


def grad_desc(x, y):
  m = b = 0
  iterations = 1000
  n = len(x)
  learning = 0.005

 
  plt.scatter(x, y, color='red', marker='+', zorder=5)

  for i in range(iterations):
    ypred = m * x + b
    cost = (1 / n) * sum((y - ypred) * (y - ypred))
    md = -(2 / n) * sum(x * (y - ypred))
    bd = -(2 / n) * sum(y - ypred)

    m = m - learning * md
    b = b - learning * bd
    print(f'm: {m:.4f}, b: {b:.4f}, iter: {i}, cost: {cost:.4f}')

    # Plot every 50th line 
    if i % 50 == 0:
      plt.plot(x, ypred, color='green', alpha=0.5)

  plt.xlabel('X')
  plt.ylabel('Y')
  plt.title('Gradient Descent Fit')
  plt.show() 

x = np.array([1, 4, 8, 12, 14])
y = np.array([4, 9, 18, 25, 30])
grad_desc(x, y)
