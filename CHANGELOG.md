# Changelog

Format mengikuti [Keep a Changelog](https://keepachangelog.com/) dan
[Semantic Versioning](https://semver.org/).

## [0.1.0] - 2026-12-21
### Added
- Struktur monorepo (`hardware/`, `firmware/`, `ros2_ws/`, `docker/`, `docs/`),
  `.gitignore`, `.gitattributes`
- Pengendali PID diskrit dengan saturasi keluaran
- Fitur anti-windup (conditional integration) pada integrator PID
- Unit test PID dan anti-windup (pytest)
- Pipeline CI GitHub Actions `robot-ci`
- Dokumentasi README, CONTRIBUTING, CHANGELOG
