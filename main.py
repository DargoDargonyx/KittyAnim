import pygame
import moderngl
import numpy as np
import math

from engine.Camera import Camera
from engine.Renderer import Renderer
from engine.scene.Scene import Scene
from engine.scene.Element import *
from engine.graphics.shaders import *

from engine.ui.UI import *
from engine.ui.UIElement import *
from engine.ui.UIRenderer import *


# Initialize the UI
def create_ui(ctx):
    ui = UI(window_size=(1000, 700))
    ui_program = ctx.program(
        vertex_shader=UI_VERTEX_SHADER,
        fragment_shader=UI_FRAGMENT_SHADER
    )
    panel = UIPanel(
        title='Sidebar',
        position=(10, 10),
        size=(250, 680),
        bg_color=(0.12, 0.13, 0.17),
        border_color=(0.35, 0.4, 0.5),
        border_width=2
    )
    ui.root.adopt_child(panel)
    renderer = UIRenderer(ctx, ui_program, (1000, 700))

    return ui, renderer


def create_scene():
    scene = Scene(window_size=(1000, 700))
    ctx = scene.ctx
    # Compile shaders
    scene_program = ctx.program(
        vertex_shader=VERTEX_SHADER,
        fragment_shader=FRAGMENT_SHADER
    )

    # Create plane for the ground
    plane = Plane(
        ctx,
        scene_program,
        (0.3, 0.35, 0.4),
        title='Ground',
        width=20.0,
        depth=20.0,
    )
    scene.root.adopt_child(plane)
    # Create ball
    ball = Ball(
        ctx,
        scene_program,
        (0.1, 0.4, 1.0),
        title='MyBall',
        radius=1.0,
        segments=48,
        rings=24
    )
    ball.transform.position = np.array([0, 4, 0], dtype='f4')
    ball.transform.scale = np.array([1, 1, 1], dtype='f4')
    scene.root.adopt_child(ball)

    renderer = Renderer(scene.ctx, scene_program)
    return scene, renderer


# Main function
def main():
    scene, scene_renderer = create_scene()
    ui, ui_renderer = create_ui(scene.ctx)
    camera = Camera()
    elapsed = 0.0

    # Main loop
    while scene.running:
        dt = scene.tick()
        elapsed += dt
        scene.process_events()
        
        # Update
        ui.update(dt)
        scene.update(dt)
        
        # Render 3D first, then UI
        scene_renderer.render(
            scene,
            camera,
            scene.window_size[0],
            scene.window_size[1]
        )
        ui_renderer.render(ui)

        scene.present()

    # Cleanup
    # TODO: Implement a cleanup feature for elements
    # ball.mesh.release()
    # program.release()
    scene.shutdown()

if __name__ == "__main__":
    main()
