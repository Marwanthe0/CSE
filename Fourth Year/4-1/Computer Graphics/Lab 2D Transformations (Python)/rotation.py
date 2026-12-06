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

# Rotation angle (degrees -> radians)
deg = 45
rad = np.deg2rad(deg)
cos_val, sin_val = np.cos(rad), np.sin(rad)

# 2D rotation matrix
rot_matrix = np.array([
    [cos_val, -sin_val, 0],
    [sin_val,  cos_val, 0],
    [0, 0, 1],
])

rotated_vertices = apply_transform(base_vertices, rot_matrix)

# Render both shapes
fig, ax = plt.subplots()
ax.plot(base_vertices[:, 0], base_vertices[:, 1], color='blue', marker='o', label='Original Triangle')
ax.plot(rotated_vertices[:, 0], rotated_vertices[:, 1], color='red', marker='o', label='Rotated Triangle')

ax.set_title('2D Rotation (45 Degrees)')
ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.grid(True)
ax.set_aspect('equal')
ax.legend()
plt.show()
