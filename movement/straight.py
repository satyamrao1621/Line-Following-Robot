
class StraightMovement:

    def __init__(self, robot):
        self.robot = robot

    def move(self, speed=100):
        self.robot.left_motor.set_speed(speed)
        self.robot.right_motor.set_speed(speed)

    def stop(self):
        self.robot.left_motor.stop()
        self.robot.right_motor.stop()
