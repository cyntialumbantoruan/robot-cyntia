# robot-Cyntia

Repositori monorepo latihan Version Control & CI/CD untuk Robotika (Modul Week 8).

## Struktur

```
robot-sara/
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
