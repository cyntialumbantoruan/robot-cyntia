"""Unit test untuk pengendali PID."""
import pytest

from robot_control.pid import PID


def test_proporsional_saja():
    pid = PID(kp=0.5, ki=0.0, kd=0.0, out_min=-10, out_max=10)
    # error = 2 - 0 = 2  ->  u = 0.5 * 2 = 1.0
    assert pid.update(setpoint=2.0, measurement=0.0, dt=0.1) == pytest.approx(1.0)


def test_integral_bertambah():
    pid = PID(kp=0.0, ki=1.0, kd=0.0, out_min=-10, out_max=10)
    pid.update(1.0, 0.0, 0.1)          # integral = 0.1
    u = pid.update(1.0, 0.0, 0.1)      # integral = 0.2
    assert u == pytest.approx(0.2)


def test_derivatif_langkah_pertama_nol():
    pid = PID(kp=0.0, ki=0.0, kd=1.0, out_min=-10, out_max=10)
    assert pid.update(1.0, 0.0, 0.1) == pytest.approx(0.0)


def test_keluaran_tersaturasi():
    pid = PID(kp=100.0, ki=0.0, kd=0.0, out_min=-1.0, out_max=1.0)
    assert pid.update(10.0, 0.0, 0.1) == pytest.approx(1.0)
    assert pid.update(-10.0, 0.0, 0.1) == pytest.approx(-1.0)


def test_reset_mengosongkan_integral():
    pid = PID(kp=0.0, ki=1.0, kd=0.0)
    pid.update(1.0, 0.0, 0.1)
    pid.reset()
    assert pid.integral == 0.0


def test_dt_tidak_valid():
    pid = PID(kp=1.0, ki=0.0, kd=0.0)
    with pytest.raises(ValueError):
        pid.update(1.0, 0.0, 0.0)
