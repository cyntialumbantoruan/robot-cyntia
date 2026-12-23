"""Pengendali PID sederhana untuk kendali kecepatan motor."""


class PID:
    """Pengendali PID diskrit dengan saturasi keluaran dan anti-windup.

    u = Kp*e + Ki*integral(e) + Kd*de/dt, lalu dibatasi ke [out_min, out_max]

    Anti-windup (metode conditional integration / clamping):
    integrator TIDAK ditambah ketika keluaran sudah saturasi DAN error
    masih mendorong ke arah saturasi yang sama. Tanpa ini, integral terus
    menumpuk ("windup") sehingga robot overshoot besar dan lambat pulih.
    """

    def __init__(self, kp: float, ki: float, kd: float,
                 out_min: float = -1.0, out_max: float = 1.0,
                 anti_windup: bool = True):
        if out_min >= out_max:
            raise ValueError("out_min harus lebih kecil dari out_max")
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.out_min = out_min
        self.out_max = out_max
        self.anti_windup = anti_windup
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

        if self._prev_error is None:
            d = 0.0
        else:
            d = self.kd * (error - self._prev_error) / dt
        self._prev_error = error

        # Calon nilai integral jika error langkah ini ditambahkan
        integral_baru = self.integral + error * dt
        u_mentah = p + self.ki * integral_baru + d
        u = self._clamp(u_mentah)

        saturasi_atas = u_mentah > self.out_max and error > 0
        saturasi_bawah = u_mentah < self.out_min and error < 0

        if self.anti_windup and (saturasi_atas or saturasi_bawah):
            # Bekukan integrator: jangan tambah integral
            u = self._clamp(p + self.ki * self.integral + d)
        else:
            self.integral = integral_baru

        return u
