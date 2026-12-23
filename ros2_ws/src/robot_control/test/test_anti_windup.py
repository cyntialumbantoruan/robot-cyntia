"""Unit test untuk fitur anti-windup pada PID."""
from robot_control.pid import PID


def _jalankan_saturasi(pid, langkah=100):
    # Setpoint jauh di atas kemampuan aktuator -> keluaran saturasi terus
    for _ in range(langkah):
        pid.update(setpoint=10.0, measurement=0.0, dt=0.1)


def test_integral_tidak_menumpuk_dengan_anti_windup():
    pid = PID(kp=1.0, ki=1.0, kd=0.0, out_min=-1.0, out_max=1.0, anti_windup=True)
    _jalankan_saturasi(pid)
    assert abs(pid.integral) < 1.0


def test_integral_menumpuk_tanpa_anti_windup():
    pid = PID(kp=1.0, ki=1.0, kd=0.0, out_min=-1.0, out_max=1.0, anti_windup=False)
    _jalankan_saturasi(pid)
    assert pid.integral > 50.0  # windup terjadi


def test_pulih_cepat_saat_setpoint_turun():
    pid = PID(kp=1.0, ki=1.0, kd=0.0, out_min=-1.0, out_max=1.0, anti_windup=True)
    _jalankan_saturasi(pid)
    # Sekarang robot melewati target: error negatif
    u = pid.update(setpoint=0.0, measurement=0.5, dt=0.1)
    assert u < 0.0  # langsung mengerem, tidak tertahan integral besar


def test_tanpa_anti_windup_lambat_pulih():
    pid = PID(kp=1.0, ki=1.0, kd=0.0, out_min=-1.0, out_max=1.0, anti_windup=False)
    _jalankan_saturasi(pid)
    u = pid.update(setpoint=0.0, measurement=0.5, dt=0.1)
    assert u == 1.0  # masih saturasi positif karena integral menumpuk
