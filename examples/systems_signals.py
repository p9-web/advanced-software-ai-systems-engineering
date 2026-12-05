"""Executable SLI and point-in-time feature examples."""

from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Measurement:
    occurred_at: int
    ingested_at: int
    celsius: float


def features_at(measurements, decision_at):
    """Return mean and observation count for the 24 hours before a decision."""
    values = [
        row.celsius
        for row in measurements
        if decision_at - 24 <= row.occurred_at < decision_at
        and row.ingested_at <= decision_at
    ]
    return (sum(values) / len(values), len(values)) if values else (None, 0)


def sli_and_burn(eligible, good, target):
    if not 0 <= good <= eligible or not 0 < target < 1:
        raise ValueError("invalid SLI inputs")
    if eligible == 0:
        return None, None
    sli = Fraction(good, eligible)
    return sli, (1 - sli) / (1 - target)


def check():
    measurements = [
        Measurement(0, 0, 20),
        Measurement(12, 20, 30),
        Measurement(23, 25, 90),  # Reaches the system after the decision.
        Measurement(24, 24, 50),  # Excluded by the window's upper boundary.
    ]
    assert features_at(measurements, 24) == (25, 2)
    assert features_at(measurements, -1) == (None, 0)
    assert sli_and_burn(2000, 1970, Fraction(995, 1000)) == (Fraction(985, 1000), 3)
    assert sli_and_burn(0, 0, Fraction(995, 1000)) == (None, None)
    print("Signals: feature windows, late arrivals, burn rate and empty traffic passed.")


if __name__ == "__main__":
    check()
