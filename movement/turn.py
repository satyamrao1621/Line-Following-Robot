
class TurnMovement:

    def __init__(self, robot):
        self.robot = robot

    def turn_left(self, speed=80):
        self.robot.left_motor.set_speed(-speed)
        self.robot.right_motor.set_speed(speed)

    def turn_right(self, speed=80):
        self.robot.left_motor.set_speed(speed)
        self.robot.right_motor.set_speed(-speed)

    def stop(self):
        self.robot.left_motor.stop()
        self.robot.right_motor.stop()
