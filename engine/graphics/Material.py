import numpy as np


# Material
class Material:
    def __init__(self, color=(1.0, 1.0, 1.0), roughness=0.5, metallic=0.0):
        self.color = color
        self.roughness = roughness
        self.metallic = metallic

    def apply(self, program):
        program['object_color'].value = self.color


# PhysicsMaterial, for fun
class PhysicsMaterial(Material):
    def __init__(self, color, restitution=0.5, friction=0.5):
        super().__init__(color)
        self.restitution = restitution
        self.friction = friction
