# robot-Cyntia

Repositori monorepo latihan Version Control & CI/CD untuk Robotika (Modul Week 8).

## Struktur

```
robot-cyntia/
├── hardware/                 # skematik, BOM, tautan CAD
├── firmware/                 # low level: STM32/ESP32
├── ros2_ws/src/
│   ├── robot_description/    # URDF/Xacro, mesh (LFS)
│   ├── robot_control/        # kendali (PID)
│   ├── robot_navigation/     # Nav2, SLAM
│   └── robot_perception/     # deteksi objek, AI
├── docker/                   # lingkungan build
├── docs/                     # dokumentasi
└── .github/workflows/        # pipeline CI/CD
```

## Pengendali PID

Kode ada di `ros2_ws/src/robot_control/robot_control/pid.py`.

```python
from robot_control.pid import PID

pid = PID(kp=1.2, ki=0.4, kd=0.05, out_min=-1.0, out_max=1.0)
u = pid.update(setpoint=1.0, measurement=0.8, dt=0.01)  # u = duty PWM -1..1
```

## Menjalankan unit test

```bash
pip install -r requirements-dev.txt
pytest -v
```

Unit test juga dijalankan otomatis oleh GitHub Actions (`.github/workflows/robot-ci.yml`)
setiap ada push ke `main` dan setiap Pull Request.
