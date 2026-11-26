import numpy as np
from engine.math.matrices import compose


class Transform:
    def __init__(self):
        self.position = np.zeros(3, dtype=np.float32)
        self.rotation = np.zeros(3, dtype=np.float32)
        self.scale = np.ones(3, dtype=np.float32)

    def matrix(self):
        return compose(
            self.position,
            self.rotation,
            self.scale
        )
