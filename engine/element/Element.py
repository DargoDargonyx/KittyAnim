from engine.element.Layout import *
from engine.element.Transform import Transform
from engine.element.Material import *
from engine.graphics.Mesh import *


# Elements
class Element:
    def __init__(self, label=None):
        self.label = label
        self.parent = None
        self.children = {}
        self.transform = Transform()
        self.mesh = None
        self.unknown_counter = 0
   
    def update(self, dt):
        raise NotImplementedError(f'The update method has not been implemented.')

    def render(self, renderer, world_matrix):
        raise NotImplementedError(f'The render method has not been implemented.')

    def adopt_child(self, child):
        # Remove previous parent if one exists
        if child.parent is not None:
            child.parent.remove_child(child)
        child.parent = self
        
        if child.label is None:
            key = str(self.unknown_counter)
            self.unknown_counter += 1
        else:
            key = child.label
        self.children[key] = child

    def disown_child(self, child):
        for key, value in list(self.children.items()):
            if value is child:
                del self.children[key]
                child.parent = None
                return
        raise ValueError("Child not found")

    def local_matrix(self):
        return self.transform.matrix()

    def world_matrix(self):
        local = self.local_matrix()
        if self.parent is None:
            return local
        return self.parent.world_matrix() @ local

    def find(self, label):
        if self.label == label:
            return self
        for child in self.children:
            result = child.find(label)
            if result is not None:
                return result
        return None

    def set_renderer(self, renderer):
        self.renderer = renderer

    def release(self):
        if self.mesh is not None:
            self.mesh.release()
        for child in self.children.values():
            child.release()


# IterableElement
class IterableElement(Element):
    def __init__(self, label=None):
        super().__init__(label)

    def __len__(self):
        return len(self.children)

    def __getitem__(self, key):
        if key not in self.children:
            raise ValueError(f'No element with a title of "{key}" can be found.')
        return self.children[key]

    def __iter__(self):
        return iter(self.children.values())

    def __contains__(self, key):
        return key in self.children


# Blank panel, mostly used like a CSS div
class Panel(IterableElement):
    def __init__(self, layout=None, bg_color=None, label=None):
        super().__init__(label=label)
        self.layout = layout
        if self.layout == None:
            self.layout = FreeLayout()
        self.bg_color = bg_color

    def update(self, dt):
        pass

    def render(self, renderer, world_matrix):
        if self.bg_color is not None:
            renderer.draw_panel(self, world_matrix)
