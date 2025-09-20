import numpy as np

import matplotlib.pyplot as plt

# Parameters for the flower
num_petals = 8
theta = np.linspace(0, 2 * np.pi, 1000)
r = 1 + 0.5 * np.sin(num_petals * theta)

# Convert polar to cartesian coordinates
x = r * np.cos(theta)
y = r * np.sin(theta)

plt.figure(figsize=(6,6))
plt.plot(x, y, color='magenta', linewidth=3)
plt.fill(x, y, color='pink', alpha=0.6)

# Draw the center of the flower
plt.scatter(0, 0, s=500, color='yellow', edgecolors='orange', zorder=5)

plt.axis('equal')
plt.axis('off')
plt.title("Wonderful Flower", fontsize=16, color='purple')
plt.show()