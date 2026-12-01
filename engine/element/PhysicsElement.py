from engine.element.Element import *
from engine.graphics.Camera import *
from engine.graphics.shaders import *
import pygame


# PhysicsRenderer
class PhysicsRenderer:
    def __init__(self, ctx, program):
        self.ctx = ctx
        self.program = program

    def render_element(self, element, parent_world=None):
        local = element.local_matrix()
        if parent_world is None:
            world = local
        else:
            world = parent_world @ local

        # rendering
        element.render(self, world)
        for _, child in element.children.items():
            self.render_element(child, world)


# PhysicsContext
class PhysicsContext(Element):
    def __init__(self, ctx, size, pos, label=None):
        super().__init__(label=label)
        self.ctx = ctx
        self.size = size
        self.pos = pos
        self.camera = Camera()
        self.compile_shaders()

    def compile_shaders(self):
        self.program = self.ctx.program(
            vertex_shader=VERTEX_SHADER,
            fragment_shader=FRAGMENT_SHADER
        )
        self.renderer = PhysicsRenderer(self.ctx, self.program)

    def update(self, dt):
        for _, child in self.children.items():
            child.update(dt)

    def render(self):
        x, y = self.pos
        width, height = self.size
        window_width, window_height = pygame.display.get_window_size()
        gl_y = window_height - y - height
        self.ctx.viewport = (x, gl_y, width, height)

        self.ctx.enable(moderngl.DEPTH_TEST)
        self.ctx.clear(0.08, 0.09, 0.13, depth=1.0)
        view = self.camera.view_matrix()
        projection = self.camera.projection_matrix(self.size[0] / self.size[1])

        self.program['view'].write(view.T.astype('f4').tobytes())
        self.program['projection'].write(projection.T.astype('f4').tobytes())
        # TODO: Need to make a light element object class
        self.program['light_position'].value = (4.0, 6.0, 5.0)

        for _, child in self.children.items():
            self.renderer.render_element(child)


# PhysicsElement
class PhysicsElement(Element):
    def __init__(self, ctx, program, color, material, label=None):
        super().__init__(label=label)
        self._type = 'Physics'
        self.program = program
        self.color = color
        self.material = material

    def update(self, dt):
        pass

    def render(self, renderer, world_matrix):
        pass


# Plane
class Plane(PhysicsElement):
    def __init__(self, ctx, program, color, material, label=None, width=10.0, depth=10.0):
        super().__init__(ctx, program, color, material, label=label)
        self.width = width
        self.depth = depth
        # Plane vertices (XZ plane)
        vertices = np.array(
            [-width/2, 0, -depth/2,  0, 1, 0,
              width/2, 0, -depth/2,  0, 1, 0,
              width/2, 0,  depth/2,  0, 1, 0,
             -width/2, 0,  depth/2,  0, 1, 0], 
            dtype='f4'
        )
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
class Ball(PhysicsElement):
    def __init__(self, ctx, program, color, material, label=None, 
                 radius=1.0, segments=32, rings=16):
        
        super().__init__(ctx, program, color, material, label=label)
        self.velocity = np.zeros(3, dtype='f4')
        self.gravity = -9.81 # meters/second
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
