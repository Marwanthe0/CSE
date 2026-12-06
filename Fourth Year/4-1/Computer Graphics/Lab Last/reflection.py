import numpy as np
from matplotlib import pyplot as plt


def apply_transform(coords, matrix):
    ones_col = np.ones((coords.shape[0], 1))
    homog_coords = np.hstack((coords, ones_col))
    result = np.dot(homog_coords, matrix.T)
    return result[:, :2]


# Base triangle vertices (closed loop)
base_vertices = np.array([
    [1, 1],
    [4, 1],
    [2, 4],
    [1, 1],
])

# 2D reflection matrix across the X-axis
x_reflect_matrix = np.array([
    [1, 0, 0],
    [0, -1, 0],
    [0, 0, 1],
])

reflected_vertices = apply_transform(base_vertices, x_reflect_matrix)

# Render both shapes
fig, ax = plt.subplots()
ax.plot(base_vertices[:, 0], base_vertices[:, 1], color='blue', marker='o', label='Original Triangle')
ax.plot(reflected_vertices[:, 0], reflected_vertices[:, 1], color='red', marker='o', label='Reflected Triangle')

ax.set_title('2D Reflection About X-axis')
ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.grid(True)
ax.set_aspect('equal')
ax.legend()
plt.show()
