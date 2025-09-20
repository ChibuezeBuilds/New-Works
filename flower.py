import numpy as np

import matplotlib.pyplot as plt

fig, ax = plt.subplots()

# Draw apple body (ellipse)
apple_body = plt.Circle((0.5, 0.5), 0.3, color='red', zorder=1)
ax.add_patch(apple_body)

# Draw apple highlight
highlight = plt.Circle((0.6, 0.6), 0.08, color='white', alpha=0.5, zorder=2)
ax.add_patch(highlight)

# Draw stem
stem_x = [0.5, 0.5]
stem_y = [0.8, 1.0]
ax.plot(stem_x, stem_y, color='brown', linewidth=4, zorder=3)

# Draw leaf
leaf_x = [0.5, 0.58, 0.65, 0.6, 0.5]
leaf_y = [0.9, 0.95, 0.92, 0.88, 0.9]
ax.fill(leaf_x, leaf_y, color='green', zorder=4)

ax.set_aspect('equal')
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis('off')
plt.show()