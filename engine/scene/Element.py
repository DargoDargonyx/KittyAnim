from engine.scene.Layout import *
from engine.scene.Transform import Transform
from engine.graphics.Material import *
from engine.graphics.Mesh import *


# Elements
class Element:
    def __init__(self, title=None):
        self.title = title
        self.parent = None
        self.children = {}
        self.transform = Transform()
        self.mesh = None
        self.material = None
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
        
        if child.title is None:
            key = str(self.unknown_counter)
            self.unknown_counter += 1
        else:
            key = child.title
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

    def find(self, title):
        if self.title == title:
            return self
        for child in self.children:
            result = child.find(title)
            if result is not None:
                return result
        return None


class IterableElement(Element):
    def __init__(self, title=None):
        super().__init__(title)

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
    def __init__(self, layout=None, title=None, bg_color=None):
        super().__init__(title=title)
        self.layout = layout
        if self.layout == None:
            self.layout = FreeLayout()
        self.bg_color = bg_color

    def update(self, dt):
        pass

    def render(self, renderer, world_matrix):
        if self.bg_color is not None:
            renderer.draw_panel(self, world_matrix)


# Plane
class Plane(Element):
    def __init__(self, ctx, program, color, title=None, width=10.0, depth=10.0):
        super().__init__(title=title)
        self.material = Material(color)
        self.width = width
        self.depth = depth

        # Plane vertices (XZ plane)
        vertices = np.array([
            # Position              # Normal
            -width/2, 0, -depth/2,  0, 1, 0,
             width/2, 0, -depth/2,  0, 1, 0,
             width/2, 0,  depth/2,  0, 1, 0,
            -width/2, 0,  depth/2,  0, 1, 0,
        ], dtype='f4')

        # Two triangles
        indices = np.array([0, 2, 1, 0, 3, 2], dtype='i4')
        self.mesh = Mesh(ctx, program, vertices, indices=indices)

    def update(self, dt):
        pass

    def render(self, renderer, world_matrix):
        renderer.program['model'].write(world_matrix.T.astype('f4').tobytes())
        self.material.apply(renderer.program)
        self.mesh.render()


# Ball
class Ball(Element):
    def __init__(self, ctx, program, color, title=None, radius=1.0, segments=32, rings=16):
        super().__init__(title=title)
        self.material = PhysicsMaterial(color, restitution=0.8)
        self.velocity = np.zeros(3, dtype='f4')
        self.gravity = -9.81
        self.radius = radius
        vertices = []
        indices = []

        # Generate vertices
        for i in range(rings + 1):
            phi = np.pi * i / rings
            for j in range(segments + 1):
                theta = 2.0 * np.pi * j / segments
                x = np.sin(phi) * np.cos(theta)
                y = np.cos(phi)
                z = np.sin(phi) * np.sin(theta)
                # Position
                vertices.extend([radius * x, radius * y, radius * z])
                # Normal
                vertices.extend([x, y, z])

        # Generate triangle indices
        for i in range(rings):
            for j in range(segments):
                first = i * (segments + 1) + j
                second = first + segments + 1
                indices.extend([first, second, first + 1, second, second + 1, first + 1])
               
        vertices = np.array(vertices, dtype='f4')
        indices = np.array(indices, dtype='i4')

        # Create GPU mesh
        self.mesh = Mesh(ctx, program, vertices, indices=indices)

    def update(self, dt):
        self.velocity[1] += self.gravity * dt
        self.transform.position += self.velocity * dt
        
        # Temporary ground collision detection
        if self.transform.position[1] < self.radius:
            self.transform.position[1] = self.radius
            if self.velocity[1] < 0:
                self.velocity[1] *= -self.material.restitution

    def render(self, renderer, world_matrix):
        renderer.program['model'].write(world_matrix.T.astype('f4').tobytes())
        self.material.apply(renderer.program)
        self.mesh.render()

    def set_radius(self, radius):
        self.radius = radius
        self.transform.scale = np.array([radius] * 3, dtype='f4')
