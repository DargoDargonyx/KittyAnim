import numpy as np
import math


# Transform
class Transform:
    def __init__(self):
        self.position = np.zeros(3, dtype=np.float32)
        self.rotation = np.zeros(3, dtype=np.float32)
        self.scale = np.ones(3, dtype=np.float32)

    def matrix(self):
        return compose(self.position, self.rotation, self.scale)



# Helper functions

def identity():
    return np.eye(4, dtype=np.float32)

def translate(position):
    m = identity()
    m[:3, 3] = list(position)
    return m

def scale_matrix(scale):
    m = identity()
    m[0, 0] = scale[0]
    m[1, 1] = scale[1]
    m[2, 2] = scale[2]
    return m

def rotate_x(angle):
    c = math.cos(angle)
    s = math.sin(angle)
    return np.array(
        [[1, 0,  0, 0],
         [0, c, -s, 0],
         [0, s,  c, 0],
         [0, 0,  0, 1]], 
        dtype=np.float32
    )

def rotate_y(angle):
    c = math.cos(angle)
    s = math.sin(angle)
    return np.array(
        [[ c, 0, s, 0],
         [ 0, 1, 0, 0],
         [-s, 0, c, 0],
         [ 0, 0, 0, 1]], 
        dtype=np.float32
    )

def rotate_z(angle):
    c = math.cos(angle)
    s = math.sin(angle)
    return np.array(
        [[c, -s, 0, 0],
         [s,  c, 0, 0],
         [0,  0, 1, 0],
         [0,  0, 0, 1]], 
        dtype=np.float32
    )

def compose(position, rotation, scaling):
    T = translate(position)
    Rx = rotate_x(rotation[0])
    Ry = rotate_y(rotation[1])
    Rz = rotate_z(rotation[2])
    R = Rz @ Ry @ Rx
    S = scale_matrix(scaling)
    return T @ R @ S
