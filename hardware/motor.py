
class Motor:

    def __init__(self, max_speed=200):

        # Motor properties
        self.speed = 0
        self.max_speed = max_speed

    # Set motor speed
    def set_speed(self, speed):

        self.speed = max(
            -self.max_speed,
            min(speed, self.max_speed)
        )

    # Get current motor speed
    def get_speed(self):

        return self.speed

    # Stop motor
    def stop(self):

        self.speed = 0
