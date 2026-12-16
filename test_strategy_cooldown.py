from collections import deque

import pytest

import config
from KalmanFilter import Strategy

WINDOW = 1000


def _primed_strategy(max_hold_days=100):
    """Strategy with a hand-filled buffer (mean 0, std ~1) and beta=0, so spread == price_a == z."""
    s = Strategy(use_kalman=False)
    s.beta = 0.0
    s.alpha = 0.0
    s.rolling_window = WINDOW
    s.max_hold_days = max_hold_days
    s.spread_buffer = deque([1.0 if i % 2 else -1.0 for i in range(WINDOW)], maxlen=WINDOW)
    return s


def _step(s, z):
    return s.generate_signal(z, 1.0)


@pytest.fixture(autouse=True)
def _thresholds(monkeypatch):
    monkeypatch.setattr(config, "STOP_LOSS_Z", 3.5)
    monkeypatch.setattr(config, "EXIT_Z", 0.5)


def test_no_reentry_after_stop_loss_until_z_back_inside_exit_band():
    s = _primed_strategy()
    assert _step(s, -2.5)["position"] == "long"
    out = _step(s, -4.0)
    assert out["position"] == "flat" and out["exit_reason"] == "stop_loss"

    assert _step(s, -2.5)["position"] == "flat"   # would re-enter without the cooldown
    assert _step(s, -3.0)["position"] == "flat"
    assert _step(s, 0.0)["position"] == "flat"    # back inside EXIT_Z: cooldown cleared
    assert _step(s, -2.5)["position"] == "long"   # entries allowed again


def test_no_reentry_after_time_stop():
    s = _primed_strategy(max_hold_days=2)
    assert _step(s, -2.5)["position"] == "long"
    assert _step(s, -2.5)["position"] == "long"
    out = _step(s, -2.5)
    assert out["position"] == "flat" and out["exit_reason"] == "time_stop"
    assert _step(s, -2.5)["position"] == "flat"


def test_mean_reversion_exit_does_not_block_reentry():
    s = _primed_strategy()
    assert _step(s, -2.5)["position"] == "long"
    out = _step(s, -0.3)
    assert out["exit_reason"] == "mean_reversion"
    assert _step(s, 2.5)["position"] == "short"


def test_reset_position_clears_cooldown():
    s = _primed_strategy()
    _step(s, -2.5)
    _step(s, -4.0)
    s.reset_position()
    assert _step(s, -2.5)["position"] == "long"
