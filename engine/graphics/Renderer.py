import numpy as np
import moderngl


# UIRenderer
class UIRenderer:
    def __init__(self, ctx, program, body_size):
        self.ctx = ctx
        self.program = program
        self.body_size = body_size

        # Rectangle vertices (normalized 0 to 1)
        vertices = np.array([0, 0, 1, 0, 1, 1, 0, 1], dtype='f4')
        indices = np.array([0, 1, 2, 0, 2, 3], dtype='i4')

        self.vbo = ctx.buffer(vertices.tobytes())
        self.ibo = ctx.buffer(indices.tobytes())
        self.vao = ctx.vertex_array(
            self.program,
            [(self.vbo, '2f', 'in_position')],
            index_buffer=self.ibo
        )

    def orthographic(self, width, height):
        return np.array(
            [[2 / width, 0, 0, -1],
             [0, -2 / height, 0, 1],
             [0, 0, -1, 0],
             [0, 0, 0, 1]], 
            dtype='f4'
        )

    def draw_rect(self, position, size, color):
        self.program['position'].value = tuple(position)
        self.program['size'].value = tuple(size)
        self.program['bg_color'].value = (*color, 1.0)
        self.vao.render(mode=moderngl.TRIANGLES)

    def draw_border(self, position, size, color, thickness):
        x, y = position
        width, height = size
        # Top
        self.draw_rect((x, y), (width, thickness), color)
        # Bottom
        self.draw_rect((x, y + height - thickness), (width, thickness), color)
        # Left
        self.draw_rect((x, y), (thickness, height), color)
        # Right
        self.draw_rect((x + width - thickness, y), (thickness, height), color)

    def render_element(self, element):
        if not getattr(element, 'visible', True):
            return
        if hasattr(element, 'bg_color') and element.bg_color is not None:
            self.draw_rect(
                element.pos, 
                element.size, 
                element.bg_color
            )
        if getattr(element, 'border_width', 0) > 0:
            self.draw_border(
                element.pos,
                element.size,
                element.border_color,
                element.border_width
            )
        for child in element.children.values():
            self.render_element(child)

    def render(self, element):
        width, height = self.body_size
        self.ctx.viewport = (0, 0, width, height)
        self.program['projection'].write(
            self.orthographic(width, height).T.astype('f4').tobytes()
        )
        self.render_element(element)

    def release(self):
        self.vao.release()
        self.vbo.release()
        self.ibo.release()
