class PID:
    def __init__(self, kp, ki, kd, setpoint=0.0, output_limits=(None, None)):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.setpoint = setpoint

        self._integral = 0.0
        self._prev_error = None

        self.min_output, self.max_output = output_limits

    def reset(self):
        self._integral = 0.0
        self._prev_error = None

    def __call__(self, measurement, dt):
        # Compute error
        error = self.setpoint - measurement

        # Proportional term
        p = self.kp * error

        # Integral term
        self._integral += error * dt
        i = self.ki * self._integral

        # Derivative term
        if self._prev_error is None:
            d = 0.0
        else:
            d = self.kd * (error - self._prev_error) / dt

        self._prev_error = error

        # Combine terms
        output = p + i + d

        # Clamp output if limits are set
        if self.min_output is not None:
            output = max(self.min_output, output)
        if self.max_output is not None:
            output = min(self.max_output, output)
        return output
    def __repr__(self):
        return f"{self.output}"