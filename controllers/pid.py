
class PIDController:

    def __init__(self, kp, ki, kd):

        # PID constants
        self.kp = kp
        self.ki = ki
        self.kd = kd

        # Previous and accumulated error
        self.previous_error = 0
        self.integral = 0

        # Limit integral to avoid excessive accumulation
        self.integral_limit = 100

    def calculate(self, error, dt):

        if dt <= 0:
            return 0

        # Proportional term
        proportional = self.kp * error

        # Integral term
        self.integral += error * dt

        self.integral = max(
            -self.integral_limit,
            min(self.integral, self.integral_limit)
        )

        integral_term = self.ki * self.integral

        # Derivative term
        derivative = (
            error - self.previous_error
        ) / dt

        derivative_term = self.kd * derivative

        # Final PID output
        output = (
            proportional
            + integral_term
            + derivative_term
        )

        # Store current error for next calculation
        self.previous_error = error

        return output

    def reset(self):

        self.previous_error = 0
        self.integral = 0
