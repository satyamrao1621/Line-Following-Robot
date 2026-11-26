
import pygame
import math

from hardware.motor import Motor
from hardware.sensors import IRSensor


class Robot:

    def __init__(self, x, y, angle=0):

        # Robot position
        self.x = float(x)
        self.y = float(y)

        # Robot direction
        self.angle = angle

        # Robot dimensions
        self.length = 70
        self.width = 45

        # Distance between wheels
        self.wheel_base = 55

        # Motors
        self.left_motor = Motor()
        self.right_motor = Motor()

        # Three IR sensors
        self.left_sensor = IRSensor("Left", -25)
        self.center_sensor = IRSensor("Center", 0)
        self.right_sensor = IRSensor("Right", 25)

        self.sensors = [
            self.left_sensor,
            self.center_sensor,
            self.right_sensor
        ]

        # Colors
        self.body_color = (30, 144, 255)
        self.wheel_color = (30, 30, 30)

    # Get forward and sideways directions
    def get_direction_vectors(self):

        angle_rad = math.radians(self.angle)

        forward = pygame.Vector2(
            math.cos(angle_rad),
            math.sin(angle_rad)
        )

        sideways = pygame.Vector2(
            -math.sin(angle_rad),
            math.cos(angle_rad)
        )

        return forward, sideways

    # Calculate all three sensor positions
    def get_sensor_positions(self):

        forward, sideways = self.get_direction_vectors()

        center = pygame.Vector2(
            self.x,
            self.y
        )

        positions = []

        for sensor in self.sensors:

            position = (
                center
                + forward * (self.length / 2)
                + sideways * sensor.offset
            )

            positions.append(position)

        return positions

    # Read all three sensors
    def update_sensors(self, track):

        positions = self.get_sensor_positions()

        readings = []

        for sensor, position in zip(
            self.sensors,
            positions
        ):

            value = sensor.read(
                track,
                position
            )

            readings.append(value)

        return readings

    # Differential drive movement
    def update(self, dt):

        left_speed = self.left_motor.get_speed()
        right_speed = self.right_motor.get_speed()

        # Linear velocity
        linear_velocity = (
            left_speed + right_speed
        ) / 2

        # Angular velocity
        angular_velocity = (
            left_speed - right_speed
        ) / self.wheel_base

        angle_rad = math.radians(self.angle)

        # Update X position
        self.x += (
            linear_velocity
            * math.cos(angle_rad)
            * dt
        )

        # Update Y position
        self.y += (
            linear_velocity
            * math.sin(angle_rad)
            * dt
        )

        # Update robot angle
        self.angle += math.degrees(
            angular_velocity * dt
        )

    # Draw robot
    def draw(self, screen):

        center = pygame.Vector2(
            self.x,
            self.y
        )

        forward, sideways = self.get_direction_vectors()

        half_length = self.length / 2
        half_width = self.width / 2

        corners = [

            center + forward * half_length + sideways * half_width,

            center + forward * half_length - sideways * half_width,

            center - forward * half_length - sideways * half_width,

            center - forward * half_length + sideways * half_width

        ]

        # Draw robot body
        pygame.draw.polygon(
            screen,
            self.body_color,
            corners
        )

        pygame.draw.polygon(
            screen,
            (0, 0, 0),
            corners,
            2
        )

        # Draw wheels
        for side in [-1, 1]:

            wheel_center = (
                center
                + sideways * side * (self.width / 2 + 5)
            )

            wheel_forward = forward * 17.5
            wheel_side = sideways * 6

            wheel_corners = [

                wheel_center + wheel_forward + wheel_side,

                wheel_center + wheel_forward - wheel_side,

                wheel_center - wheel_forward - wheel_side,

                wheel_center - wheel_forward + wheel_side

            ]

            pygame.draw.polygon(
                screen,
                self.wheel_color,
                wheel_corners
            )

        # Draw sensors
        sensor_positions = self.get_sensor_positions()

        for sensor, position in zip(
            self.sensors,
            sensor_positions
        ):

            if sensor.value == 1:
                color = (0, 255, 0)
            else:
                color = (255, 0, 0)

            pygame.draw.circle(
                screen,
                color,
                (round(position.x), round(position.y)),
                6
            )

        # Direction indicator
        front = (
            center
            + forward * (self.length / 2 + 15)
        )

        pygame.draw.line(
            screen,
            (255, 0, 0),
            center,
            front,
            3
        )
