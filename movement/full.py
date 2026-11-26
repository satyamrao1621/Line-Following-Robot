
from movement.straight import StraightMovement
from movement.turn import TurnMovement


class FullMovement:

    def __init__(self, robot):

        self.straight = StraightMovement(robot)
        self.turn = TurnMovement(robot)

    def forward(self, speed=100):
        self.straight.move(speed)

    def left(self, speed=80):
        self.turn.turn_left(speed)

    def right(self, speed=80):
        self.turn.turn_right(speed)

    def stop(self):
        self.straight.stop()
