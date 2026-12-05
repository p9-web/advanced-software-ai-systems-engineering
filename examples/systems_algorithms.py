"""Weighted interval scheduling and an independent exhaustive oracle."""

from bisect import bisect_right
from dataclasses import dataclass
from itertools import combinations
from random import Random


@dataclass(frozen=True)
class Reservation:
    start: int
    end: int
    value: int

    def __post_init__(self):
        if self.start >= self.end:
            raise ValueError("interval must have positive duration")


def schedule(requests):
    ordered = sorted(requests, key=lambda request: request.end)
    ends = [request.end for request in ordered]
    # compatible[i] is a prefix length, so it indexes the DP table directly.
    compatible = [
        bisect_right(ends, request.start, hi=index)
        for index, request in enumerate(ordered)
    ]
    best = [0]
    for index, request in enumerate(ordered):
        best.append(max(best[index], request.value + best[compatible[index]]))

    chosen = []
    prefix = len(ordered)
    while prefix:
        if best[prefix] == best[prefix - 1]:
            prefix -= 1
        else:
            chosen.append(ordered[prefix - 1])
            prefix = compatible[prefix - 1]

    return best[-1], list(reversed(chosen))


def exhaustive_value(requests):
    best = 0
    for size in range(1, len(requests) + 1):
        for subset in combinations(requests, size):
            ordered = sorted(subset, key=lambda request: request.start)
            if all(a.end <= b.start for a, b in zip(ordered, ordered[1:])):
                best = max(best, sum(request.value for request in ordered))
    return best


def check():
    requests = [Reservation(0, 2, 3), Reservation(2, 4, 3), Reservation(0, 4, 10)]
    assert schedule(requests) == (10, [requests[2]])
    assert schedule([]) == (0, [])
    rng = Random(2026)
    for _ in range(100):
        requests = []
        for _ in range(rng.randrange(10)):
            start = rng.randrange(8)
            requests.append(Reservation(start, start + rng.randrange(1, 5), rng.randrange(-3, 12)))
        value, chosen = schedule(requests)
        assert value == exhaustive_value(requests)
        assert value == sum(request.value for request in chosen)
        assert all(a.end <= b.start for a, b in zip(chosen, chosen[1:]))
    print("Scheduling: worked example, empty input and 100 oracle comparisons passed.")


if __name__ == "__main__":
    check()
