from engine.scene.Element import Element, Panel
import pygame
import moderngl


class Scene():
    def __init__(self, layout=None, window_size=(800, 600)):
        self.root = Panel(layout=layout, title='root')
        self.window_size = window_size
        
        pygame.init()
        pygame.display.set_mode(
            self.window_size,
            pygame.OPENGL | pygame.DOUBLEBUF
        )

        self.ctx = moderngl.create_context()
        self.clock = pygame.time.Clock()
        self.running = True

    def process_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.running = False

    def tick(self):
        return self.clock.tick(60) / 1000.0

    def _update_element(self, element, dt):
        element.update(dt)
        for child in element.children.values():
            self._update_element(child, dt)

    def update(self, dt):
        self._update_element(self.root, dt)

    def present(self):
        pygame.display.flip()

    def shutdown(self):
        self.ctx.release()
        pygame.quit()
