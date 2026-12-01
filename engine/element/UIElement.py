from engine.element.Element import *


# UIElement
class UIElement(Element):
    def __init__(self, label=None, pos=None, size=None):
        super().__init__(label=label)
        self._type = 'UI'
        self.pos = np.array(pos, dtype='f4')
        self.size = np.array(size, dtype='f4')
        self.visible = True
   
    def orthographic(self, width, height):
        return np.array(
            [[2 / width, 0, 0, -1],
             [0, -2 / height, 0, 1],
             [0, 0, -1, 0],
             [0, 0, 0, 1]], 
            dtype='f4'
        )

    def update(self, dt):
        raise NotImplementedError(f'The update method has not been implemented.')

    def render(self, renderer, world_matrix):
        raise NotImplementedError(f'The render method has not been implemented.')


# UIPanel
class UIPanel(UIElement, Panel):
    def __init__(self, label=None, pos=None, size=None, layout=None, 
                 bg_color=None, border_color=None, border_width=0):
        
        super().__init__(label=label, pos=pos, size=size)
        self.bg_color = bg_color
        self.border_color = border_color
        self.border_width = border_width

    def update(self, dt):
        pass

    def render(self, renderer, world_matrix):
        if self.bg_color is not None:
            renderer.draw_panel(self, world_matrix)
