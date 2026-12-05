"""Sac à dos 0–1 et comparaison à l'énumération exhaustive."""

from itertools import combinations
from random import Random


def schedule(tasks, budget):
    values = [[0] * (budget + 1)]
    for duration, value in tasks:
        previous = values[-1]
        row = previous[:]
        for capacity in range(duration, budget + 1):
            row[capacity] = max(previous[capacity], value + previous[capacity - duration])
        values.append(row)

    capacity = budget
    indices = []
    for index in range(len(tasks) - 1, -1, -1):
        if values[index + 1][capacity] > values[index][capacity]:
            indices.append(index)
            capacity -= tasks[index][0]
    return values[-1][budget], list(reversed(indices))


def exhaustive_value(tasks, budget):
    best = 0
    for size in range(len(tasks) + 1):
        for subset in combinations(tasks, size):
            if sum(duration for duration, _ in subset) <= budget:
                best = max(best, sum(value for _, value in subset))
    return best


def main():
    tasks = [(3, 10), (2, 6), (2, 7)]
    result = schedule(tasks, 4)
    assert result == (13, [1, 2])

    rng = Random(422)
    for _ in range(20):
        tasks = [(rng.randint(1, 6), rng.randint(-3, 10)) for _ in range(7)]
        budget = rng.randint(0, 15)
        value, selected = schedule(tasks, budget)
        assert sum(tasks[idx][0] for idx in selected) <= budget
        assert sum(tasks[idx][1] for idx in selected) == value == exhaustive_value(tasks, budget)
    print("Valeur optimale et tâches (indices à partir de zéro) :", result)
    print("20 instances vérifiées par énumération.")


if __name__ == "__main__":
    main()
