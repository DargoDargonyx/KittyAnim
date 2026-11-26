from engine.ui.UIElement import UIPanel

# UI
class UI:
    def __init__(self, window_size):
        self.root = UIPanel(title='UIRoot', bg_color=None)
        self.window_size = window_size

    def update(self, dt):
        self.root.update(dt)

    def process_event(self, event):
        pass
