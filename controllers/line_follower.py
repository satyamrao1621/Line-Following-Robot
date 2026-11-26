
from controllers.pid import PIDController


class LineFollowerController:

    def __init__(self, robot):

        self.robot = robot

        self.pid = PIDController(
            kp=28,
            ki=0,
            kd=0
        )

        # Normal movement
        self.base_speed = 145
        self.min_speed = 32

        # Normal steering
        self.max_correction = 20
        self.smoothed_correction = 0
        self.smoothing_factor = 0.45

        # Sharp turn settings
        self.turn_outer_speed = 45
        self.turn_inner_speed = -20

        # Turn memory
        self.turn_lock = None
        self.turn_elapsed = 0
        self.max_turn_time = 2.5

        # Last known direction
        self.last_error = 0
        self.last_direction = 1

        self.line_lost = False

    def calculate_error(self, readings):

        if readings == [0, 1, 0]:
            error = 0

        elif readings == [1, 1, 0]:
            error = -0.5

        elif readings == [0, 1, 1]:
            error = 0.5

        elif readings == [1, 0, 0]:
            error = -1

        elif readings == [0, 0, 1]:
            error = 1

        elif readings == [1, 1, 1]:
            error = 0

        else:
            error = self.last_error

        self.last_error = error

        return error

    def sharp_turn(self, direction, dt):

        self.turn_elapsed += dt

        if self.turn_elapsed > self.max_turn_time:

            self.robot.left_motor.stop()
            self.robot.right_motor.stop()

            return self.last_error, 0

        if direction == 1:

            # Turn right
            self.robot.left_motor.set_speed(
                self.turn_outer_speed
            )

            self.robot.right_motor.set_speed(
                self.turn_inner_speed
            )

        else:

            # Turn left
            self.robot.left_motor.set_speed(
                self.turn_inner_speed
            )

            self.robot.right_motor.set_speed(
                self.turn_outer_speed
            )

        return direction, direction * 30

    def follow_line(self, readings, dt):

        # 1. Detect a sharp turn
        if self.turn_lock is None:

            if readings == [0, 0, 1]:

                self.turn_lock = 1
                self.last_direction = 1
                self.turn_elapsed = 0

            elif readings == [1, 0, 0]:

                self.turn_lock = -1
                self.last_direction = -1
                self.turn_elapsed = 0

            elif readings == [0, 0, 0]:

                # Lost line: search in last known direction
                self.turn_lock = self.last_direction
                self.turn_elapsed = 0
                self.line_lost = True

        # 2. Continue committed turn until center detects line
        if self.turn_lock is not None:

            if readings[1] == 1:

                self.turn_lock = None
                self.turn_elapsed = 0
                self.line_lost = False

                self.pid.reset()
                self.smoothed_correction = 0

            else:

                return self.sharp_turn(
                    self.turn_lock,
                    dt
                )

        # 3. Normal line following
        error = self.calculate_error(readings)

        if error > 0:
            self.last_direction = 1

        elif error < 0:
            self.last_direction = -1

        # 4. PID correction
        target_correction = self.pid.calculate(
            error,
            dt
        )

        target_correction = max(
            -self.max_correction,
            min(target_correction, self.max_correction)
        )

        # 5. Smooth steering
        self.smoothed_correction += (
            self.smoothing_factor
            * (target_correction - self.smoothed_correction)
        )

        correction = self.smoothed_correction

        # 6. Adaptive speed
        current_speed = max(
            self.min_speed,
            self.base_speed - 13 * abs(error)
        )

        # 7. Motor control
        left_speed = current_speed + correction
        right_speed = current_speed - correction

        self.robot.left_motor.set_speed(left_speed)
        self.robot.right_motor.set_speed(right_speed)

        return error, correction
