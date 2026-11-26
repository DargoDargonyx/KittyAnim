import moderngl


class Renderer:
    def __init__(self, ctx, program):
        self.ctx = ctx
        self.program = program
        self.ctx.enable(moderngl.DEPTH_TEST)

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

    def render(self, scene, camera, width, height):
        self.ctx.clear(0.08, 0.09, 0.13, depth=1.0)
        view = camera.view_matrix()
        projection = camera.projection_matrix(width / height)

        self.program['view'].write(view.T.astype('f4').tobytes())
        self.program['projection'].write(projection.T.astype('f4').tobytes())
        self.program['light_position'].value = (4.0, 6.0, 5.0)

        self.render_element(scene.root)
