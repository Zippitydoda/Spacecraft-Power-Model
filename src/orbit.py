"""Circular orbit period and sunlight/eclipse geometry calculations."""

import math
from dataclasses import dataclass

EARTH_RADIUS_KM = 6371.0
EARTH_MU_KM3_S2 = 398600.4418


@dataclass(frozen=True)
class CircularOrbit:
    """Represents a circular Earth orbit for sunlight and eclipse calculations."""

    altitude_km: float

    def __post_init__(self) -> None:
        if self.altitude_km <= 0:
            raise ValueError("Altitude must be positive.")

    @property
    def radius_km(self) -> float:
        """Orbital radius from Earth's center in kilometers."""
        return EARTH_RADIUS_KM + self.altitude_km

    @property
    def period_s(self) -> float:
        """Full orbital period in seconds."""
        return 2.0 * math.pi * math.sqrt((self.radius_km ** 3) / EARTH_MU_KM3_S2)

    @property
    def eclipse_half_angle_rad(self) -> float:
        """Half-angle of the Earth's cylindrical shadow cone in radians."""
        return math.asin(EARTH_RADIUS_KM / self.radius_km)

    @property
    def eclipse_fraction(self) -> float:
        """Fraction of each orbit spent in Earth's shadow (0.0 to 0.5)."""
        return self.eclipse_half_angle_rad / math.pi

    @property
    def eclipse_duration_s(self) -> float:
        """Time spent in eclipse per orbit, in seconds."""
        return self.period_s * self.eclipse_fraction

    @property
    def sunlight_duration_s(self) -> float:
        """Time spent in sunlight per orbit, in seconds."""
        return self.period_s - self.eclipse_duration_s

    def angle_rad(self, t_s: float) -> float:
        """Orbital angle in [0, 2*pi). 0 = sub-solar noon, pi = midnight."""
        phase = (t_s % self.period_s) / self.period_s
        return 2.0 * math.pi * phase

    def is_in_eclipse(self, t_s: float) -> bool:
        """Return True if the satellite is in Earth's shadow at time t_s."""
        angle = self.angle_rad(t_s)
        return abs(angle - math.pi) <= self.eclipse_half_angle_rad
