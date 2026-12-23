"""Pengendali PID sederhana untuk kendali kecepatan motor."""


class PID:
    """Pengendali PID diskrit.

    u = Kp*e + Ki*integral(e) + Kd*de/dt
    """

    def __init__(self, kp: float, ki: float, kd: float):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.integral = 0.0
        self._prev_error = None

    def reset(self) -> None:
        """Mengosongkan integrator dan error sebelumnya."""
        self.integral = 0.0
        self._prev_error = None

    def update(self, setpoint: float, measurement: float, dt: float) -> float:
        """Menghitung keluaran kendali untuk satu langkah waktu dt (detik)."""
        if dt <= 0:
            raise ValueError("dt harus lebih besar dari 0")

        error = setpoint - measurement

        p = self.kp * error

        self.integral += error * dt
        i = self.ki * self.integral

        if self._prev_error is None:
            d = 0.0
        else:
            d = self.kd * (error - self._prev_error) / dt
        self._prev_error = error

        return p + i + d
