"""Régression logistique avec données synthétiques, sans dépendance externe."""

from math import exp, log1p
from random import Random
from statistics import mean


def sigmoid(z):
    if z >= 0:
        return 1 / (1 + exp(-z))
    value = exp(z)
    return value / (1 + value)


def cross_entropy(z, target):
    return max(0, z) - target * z + log1p(exp(-abs(z)))


def predict(weights, inputs):
    return sigmoid(sum(weight * value for weight, value in zip(weights, inputs)))


def dataset(seed=17):
    rng = Random(seed)
    rows = []
    for week in range(24):
        for _ in range(30):
            vibration = rng.uniform(-2, 2)
            hours_since_service = rng.uniform(0, 3)
            probability = sigmoid(-3 + 1.2 * vibration + 0.8 * hours_since_service)
            target = int(rng.random() < probability)
            rows.append((week, (1, vibration, hours_since_service), target))
    return rows


def fit(rows, rate=0.2, steps=500, penalty=0.02):
    weights = [0.0, 0.0, 0.0]
    for _ in range(steps):
        errors = [predict(weights, x) - y for _, x, y in rows]
        updated = []
        for k, weight in enumerate(weights):
            gradient = mean(error * x[k] for error, (_, x, _) in zip(errors, rows))
            gradient += penalty * weight if k else 0.0
            updated.append(weight - rate * gradient)
        weights = updated
    return weights


def brier(probabilities, labels):
    return mean((p - y) ** 2 for p, y in zip(probabilities, labels))


def main():
    dx = 1e-5
    numerical = (cross_entropy(2 * dx, 1) - cross_entropy(-2 * dx, 1)) / (2 * dx)
    assert abs(numerical + 1) < 1e-5
    rows = dataset()
    train = [row for row in rows if row[0] < 16]
    test = [row for row in rows if row[0] >= 16]
    weights = fit(train)
    labels = [y for _, _, y in test]
    constant = [mean(y for _, _, y in train)] * len(test)
    rule = [0.4 if x[-1] >= 2 else 0.1 for _, x, _ in test]
    candidate = [predict(weights, x) for _, x, _ in test]
    print("Poids [intercept, vibration, heures]:", [round(w, 4) for w in weights])
    for name, probabilities in [("constante", constant), ("règle", rule), ("logistique", candidate)]:
        print(f"{name}: Brier = {brier(probabilities, labels):.4f}")
    assert brier(candidate, labels) < brier(constant, labels)


if __name__ == "__main__":
    main()
