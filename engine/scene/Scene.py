from engine.element.Element import *
from engine.element.PhysicsElement import *
from engine.element.UIElement import *
from engine.graphics.shaders import *
from engine.graphics.Renderer import *
import pygame
import moderngl


# Scene
class Scene:
    def __init__(self, layout=None, window_size=(800, 600)):
        self.window_size = window_size
        self._init_pygame()
        self.ctx = moderngl.create_context()
        self.clock = pygame.time.Clock()
        self.elapsed = 0.0
        self.running = True
        self._create_panels()

    def _init_pygame(self):
        pygame.init()
        pygame.display.set_mode(
            self.window_size, 
            pygame.OPENGL | pygame.DOUBLEBUF | pygame.RESIZABLE
        )
        pygame.display.set_caption('KittyAnim')

    def _create_panels(self):
        margin = 10
        spacing = 10
        sidebar_ratio = 0.20

        window_w, window_h = self.window_size
        available_w = window_w - (2 * margin) - spacing
        available_h = window_h - (2 * margin)
        sidebar_w = int(available_w * sidebar_ratio)
        body_w = available_w - sidebar_w
        panel_h = available_h

        # Sidebar
        self.sidebar = UIPanel(
            label='Sidebar',
            pos=(margin, margin),
            size=(sidebar_w, panel_h),
            bg_color=(0.12, 0.13, 0.17),
            border_color=(0.35, 0.4, 0.5),
            border_width=2
        )
        # SceneBody
        self.body_x = margin + sidebar_w + spacing
        self.body_y = margin
        self.body_w = body_w
        self.body_h = panel_h
        self.body = UIPanel(
            label='SceneBody',
            pos=(self.body_x, self.body_y),
            size=(self.body_w, self.body_h),
            bg_color=(0.12, 0.13, 0.17),
            border_color=(0.35, 0.4, 0.5),
            border_width=2
        )
        # PhysicsContext
        self.physics_context = PhysicsContext(
            ctx=self.ctx,
            pos=(self.body_x + self.body.border_width, 
                 self.body_y + self.body.border_width),
            size=(self.body_w - (self.body.border_width * 2), 
                  self.body_h - (self.body.border_width * 2)),
            label='TestContext'
        )

    def compile_shaders(self):
        self.ui_program = self.ctx.program(
            vertex_shader=UI_VERTEX_SHADER,
            fragment_shader=UI_FRAGMENT_SHADER
        )
        self.ui_renderer = UIRenderer(
            self.ctx, 
            self.ui_program, 
            self.window_size
        )

    def process_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.running = False

    def tick(self):
        dt = self.clock.tick(60) / 1000.0
        self.elapsed += dt
        return dt

    def _update_element(self, element, dt):
        element.update(dt)
        for child in element.children.values():
            self._update_element(child, dt)

    def update(self, dt):
        self._update_element(self.sidebar, dt)
        self._update_element(self.body, dt)
        self._update_element(self.physics_context, dt)

    def render(self):
        self.ctx.clear(0.15, 0.15, 0.18)
        window_size = pygame.display.get_window_size()
        self.ctx.viewport = (
            0, 
            0,
            window_size[0],
            window_size[1]
        )
        self.ui_renderer.render(self.sidebar)
        self.ui_renderer.render(self.body)
        self.physics_context.render()

    def present(self):
        pygame.display.flip()

    def release(self):
        self.physics_context.release()

    def shutdown(self):
        self.ctx.release()
        self.release()
        pygame.quit()
