import moderngl


# Mesh
class Mesh:
    def __init__(self, ctx, program, vertices, indices=None):
        self.ctx = ctx
        self.vbo = ctx.buffer(vertices.tobytes())
        self.ibo = None
        if indices is not None:
            self.ibo = ctx.buffer(indices.tobytes())
        self.vao = ctx.vertex_array(
            program, 
            [(self.vbo, '3f 3f', 'in_position', 'in_normal')],
            index_buffer=self.ibo
        )
        if indices is not None:
            self.vertex_count = len(indices)
        else:
            self.vertex_count = len(vertices) // 6

    def render(self):
        self.vao.render(mode=self.ctx.TRIANGLES, vertices=self.vertex_count)

    def release(self):
        self.vao.release()
        self.vbo.release()
        if self.ibo is not None:
            self.ibo.release()
