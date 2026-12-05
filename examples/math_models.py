"""Deterministic models for the mathematics and experimental methods lessons."""

from collections import deque
from itertools import product
from math import isclose, sqrt
from typing import NamedTuple


class State(NamedTuple):
    observed_free: frozenset[str]
    confirmed: frozenset[str]


def successors(state, clients, atomic_check):
    for client in clients:
        if not state.confirmed and client not in state.observed_free:
            yield f"read({client})", State(
                state.observed_free | {client}, state.confirmed
            )
        if client in state.observed_free and client not in state.confirmed:
            if not atomic_check or not state.confirmed:
                yield f"confirm({client})", State(
                    state.observed_free, state.confirmed | {client}
                )


def find_counterexample(clients, atomic_check):
    initial = State(frozenset(), frozenset())
    queue = deque([initial])
    parents = {initial: None}
    while queue:
        state = queue.popleft()
        if len(state.confirmed) > 1:
            trace = []
            while parents[state] is not None:
                action, state = parents[state]
                trace.append(action)
            return list(reversed(trace))
        for action, target in successors(state, clients, atomic_check):
            if target not in parents:
                parents[target] = action, state
                queue.append(target)
    return None


def score_interval(rate, observations, z=1.96):
    """Invert the binomial score statistic to build a Wilson interval."""
    z_squared = z**2
    scale = 1 + z_squared / observations
    center = (rate + z_squared / (2 * observations)) / scale
    radius = (
        z
        * sqrt(rate * (1 - rate) / observations + z_squared / (4 * observations**2))
        / scale
    )
    return center - radius, center + radius


def paired_permutation_pvalue(differences):
    observed = abs(sum(differences))
    assignments = list(product((-1, 1), repeat=len(differences)))
    extreme = sum(
        abs(sum(sign * effect for sign, effect in zip(signs, differences))) >= observed
        for signs in assignments
    )
    return extreme / len(assignments)


def loss(weight):
    return ((weight - 2)**2 + (2 * weight - 5)**2) / 2


def main():
    clients = ("A", "B")
    trace = find_counterexample(clients, atomic_check=False)
    assert trace == ["read(A)", "read(B)", "confirm(A)", "confirm(B)"]
    assert find_counterexample(clients, atomic_check=True) is None
    assert find_counterexample(("A",), atomic_check=False) is None

    low, high = score_interval(0, 20)
    assert isclose(low, 0, abs_tol=1e-12)
    assert isclose(high, 0.16113, abs_tol=0.00001)

    assert paired_permutation_pvalue((-5, -2, -1)) == 0.25
    assert paired_permutation_pvalue((-4, -3, 1)) == 0.5

    weight = 1.2
    step = 0.00001
    gradient = (loss(weight + step) - loss(weight - step)) / (2 * step)
    assert isclose(gradient, 5 * weight - 12, abs_tol=0.00001)

    print("Trace minimale :", " → ".join(trace))
    print("Contrôle atomique : aucun contre-exemple pour deux clients")
    print(f"Borne de Wilson pour 0/20 : {high:.4f}")
    print("Vérifications numériques et exploration réussies.")


if __name__ == "__main__":
    main()
