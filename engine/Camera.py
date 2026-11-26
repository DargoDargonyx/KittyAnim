import numpy as np
import math


# Helper function for normalizing
def normalize(v):
    return v / np.linalg.norm(v)


# Camera
class Camera:
    def __init__(self):
        self.position = np.array([5, 8, 16], dtype='f4')
        self.target = np.array([0, 0, 0], dtype='f4')
        self.up = np.array([0, 1, 0], dtype='f4')
        self.fov = math.radians(60)
        self.near = 0.1
        self.far = 100.0

    def view_matrix(self):
        forward = normalize(self.target - self.position)
        right = normalize(np.cross(forward, self.up))
        up = np.cross(right, forward)

        view = np.eye(4, dtype='f4')
        view[0, :3] = right
        view[1, :3] = up
        view[2, :3] = -forward
        view[0, 3] = -np.dot(right, self.position)
        view[1, 3] = -np.dot(up, self.position)
        view[2, 3] = np.dot(forward, self.position)
        
        return view

    def projection_matrix(self, aspect):
        f = 1.0 / math.tan(self.fov / 2)

        projection = np.zeros((4, 4), dtype='f4')
        projection[0, 0] = f / aspect
        projection[1, 1] = f
        projection[2, 2] = (self.far + self.near) / (self.near - self.far)
        projection[2, 3] = (2 * self.far * self.near) / (self.near - self.far)
        projection[3, 2] = -1

        return projection
