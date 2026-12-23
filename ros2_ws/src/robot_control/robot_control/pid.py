"""Pengendali PID sederhana untuk kendali kecepatan motor."""


class PID:
    """Pengendali PID diskrit dengan batas (saturasi) keluaran.

    u = Kp*e + Ki*integral(e) + Kd*de/dt, lalu dibatasi ke [out_min, out_max]
    """

    def __init__(self, kp: float, ki: float, kd: float,
                 out_min: float = -1.0, out_max: float = 1.0):
        if out_min >= out_max:
            raise ValueError("out_min harus lebih kecil dari out_max")
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.out_min = out_min
        self.out_max = out_max
        self.integral = 0.0
        self._prev_error = None

    def reset(self) -> None:
        """Mengosongkan integrator dan error sebelumnya."""
        self.integral = 0.0
        self._prev_error = None

    def _clamp(self, value: float) -> float:
        return max(self.out_min, min(self.out_max, value))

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

        # Saturasi: PWM motor hanya bisa -100%..100%
        return self._clamp(p + i + d)
