
class IRSensor:

    def __init__(self, name, offset):

        self.name = name

        # Sensor position relative to robot center
        self.offset = offset

        # 0 = White, 1 = Black
        self.value = 0

    # Detect black or white surface
    def read(self, track, position):

        x = position.x
        y = position.y

        if track.is_black(x, y):

            self.value = 1

        else:

            self.value = 0

        return self.value
