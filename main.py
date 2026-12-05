from engine.scene.Scene import *
from engine.element.Element import *
import numpy as np


def init_test_scene(scene):
    # Create plane for the ground
    ground_color = (0.3, 0.35, 0.4)
    ground_material = Material(ground_color)
    plane = Plane(
        scene.ctx,
        scene.physics_context.program,
        ground_color,
        ground_material,
        label='Ground',
        width=20.0,
        depth=20.0,
    )
    scene.physics_context.adopt_child(plane)
    # Create ball
    ball_color = (0.6, 0, 0.8)
    ball_material = PhysicsMaterial(ball_color)
    ball = Ball(
        scene.ctx,
        scene.physics_context.program,
        ball_color,
        ball_material,
        label='MyBall',
        radius=2.0,
        segments=48,
        rings=24
    )
    ball.transform.position = np.array([0, 10, 0], dtype='f4')
    ball.transform.scale = np.array([1, 1, 1], dtype='f4')
    scene.ball = ball
    scene.physics_context.adopt_child(ball)


# Main function
def main():
    scene = Scene(window_size=(800, 600))
    scene.compile_shaders()
    init_test_scene(scene)
    
    # Main loop
    while scene.running:
        dt = scene.tick()
        scene.process_events()
        # Update
        scene.update(dt)
        # Render
        scene.render()
        # Present
        scene.present()

    scene.shutdown()


if __name__ == "__main__":
    main()
