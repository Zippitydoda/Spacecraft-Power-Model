"""Unit tests for circular orbit period and eclipse geometry."""

import pytest
from src.orbit import CircularOrbit


def test_500km_orbit_period_and_eclipse():
    """Verify orbital period and eclipse duration for a 500 km circular orbit."""
    orbit = CircularOrbit(altitude_km=500.0)
    assert orbit.period_s / 60.0 == pytest.approx(94.47, abs=0.1)
    assert orbit.eclipse_duration_s / 60.0 == pytest.approx(35.69, abs=0.1)


def test_higher_altitude_means_less_eclipse_fraction():
    """Verify that increasing orbital altitude reduces the eclipse fraction."""
    low_orbit = CircularOrbit(altitude_km=500.0)
    high_orbit = CircularOrbit(altitude_km=2000.0)
    assert high_orbit.eclipse_fraction < low_orbit.eclipse_fraction


def test_sunlight_at_noon_and_eclipse_at_midnight():
    """Verify sunlight at sub-solar noon and eclipse at orbital midnight."""
    orbit = CircularOrbit(altitude_km=500.0)
    assert orbit.is_in_eclipse(0.0) is False
    assert orbit.is_in_eclipse(orbit.period_s / 2.0) is True
    assert orbit.is_in_eclipse(orbit.period_s) is False


def test_invalid_altitude_raises():
    """Verify that non-positive orbital altitudes raise a ValueError."""
    with pytest.raises(ValueError):
        CircularOrbit(altitude_km=0.0)
        