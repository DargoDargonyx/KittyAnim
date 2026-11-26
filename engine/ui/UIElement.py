from engine.scene.Element import Element, IterableElement
from engine.scene.Layout import *
import numpy as np


# UIElement
class UIElement(Element):
    def __init__(self, title=None, position=(0, 0), size=(100, 50)):
        super().__init__(title=title)
        self.position = np.array(position, dtype='f4')
        self.size = np.array(size, dtype='f4')
        self.visible = True
    
    def update(self, dt):
        raise NotImplementedError(f'The update method has not been implemented.')

    def render(self, renderer, world_matrix):
        raise NotImplementedError(f'The render method has not been implemented.')


# UIPanel
class UIPanel(UIElement, IterableElement):
    def __init__(self, title=None, position=(0, 0), size=(200, 150), 
                 bg_color=(0.15, 0.15, 0.18), border_color=None, border_width=0):
        
        super().__init__(title=title, position=position, size=size)
        self.bg_color = bg_color
        self.border_color = border_color
        self.border_width = border_width
        self.layout = FreeLayout()

    def update(self, dt):
        pass

    def render(self, renderer, world_matrix):
        if self.bg_color is not None:
            renderer.draw_panel(self, world_matrix)
