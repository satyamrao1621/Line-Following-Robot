
import pygame

from simulation.track import Track
from hardware.robot import Robot
from movement.full import FullMovement
from controllers.line_follower import LineFollowerController


class Simulation:

    def __init__(self):

        pygame.init()

        self.WIDTH = 1200
        self.HEIGHT = 800

        self.screen = pygame.display.set_mode(
            (self.WIDTH, self.HEIGHT)
        )

        pygame.display.set_caption(
            "Line Following Robot Simulation"
        )

        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 22)

        # Create track
        self.track = Track(self.screen)

        # Robot starts on left vertical track
        self.robot = Robot(260, 500, -90)

        # Manual movement
        self.movement = FullMovement(self.robot)

        # Automatic PID controller
        self.line_follower = LineFollowerController(
            self.robot
        )

        self.auto_mode = False

        self.error = 0
        self.correction = 0

        self.running = True

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_a:

                    self.auto_mode = not self.auto_mode

                    if self.auto_mode:
                        self.line_follower.pid.reset()
                        self.line_follower.last_error = 0
                    else:
                        self.movement.stop()

        if not self.auto_mode:

            keys = pygame.key.get_pressed()

            if keys[pygame.K_UP]:
                self.movement.forward(100)

            elif keys[pygame.K_LEFT]:
                self.movement.left(80)

            elif keys[pygame.K_RIGHT]:
                self.movement.right(80)

            else:
                self.movement.stop()

    def update(self, dt):

        readings = self.robot.update_sensors(
            self.track
        )

        if self.auto_mode:

            self.error, self.correction = (
                self.line_follower.follow_line(
                    readings, dt
                )
            )

        self.robot.update(dt)

        self.robot.update_sensors(self.track)

    def draw_text(self, message, x, y):

        text = self.font.render(
            message,
            True,
            (0, 0, 0)
        )

        self.screen.blit(text, (x, y))

    def draw(self):

        self.screen.fill((255, 255, 255))

        self.track.draw()
        self.robot.draw(self.screen)

        self.draw_text("SENSOR READINGS", 30, 20)

        labels = ["LEFT", "CENTER", "RIGHT"]

        for i, sensor in enumerate(self.robot.sensors):

            self.draw_text(
                f"{labels[i]}: {sensor.value}",
                30,
                55 + i * 30
            )

        left_speed = self.robot.left_motor.get_speed()
        right_speed = self.robot.right_motor.get_speed()

        self.draw_text(
            f"Left Motor: {left_speed:.1f}",
            30, 165
        )

        self.draw_text(
            f"Right Motor: {right_speed:.1f}",
            30, 195
        )

        mode = (
            "AUTOMATIC MODE"
            if self.auto_mode
            else "MANUAL MODE"
        )

        self.draw_text(f"Mode: {mode}", 30, 245)
        self.draw_text(f"Error: {self.error:.2f}", 30, 280)

        self.draw_text(
            f"Correction: {self.correction:.2f}",
            30, 310
        )

        self.draw_text(
            "A: Switch Manual / Automatic",
            30, 700
        )

        self.draw_text(
            "UP: Forward | LEFT: Left | RIGHT: Right",
            30, 735
        )

        pygame.display.flip()

    def run(self):

        while self.running:

            dt = self.clock.tick(60) / 1000.0

            self.handle_events()
            self.update(dt)
            self.draw()

        pygame.quit()


if __name__ == "__main__":

    simulation = Simulation()
    simulation.run()
