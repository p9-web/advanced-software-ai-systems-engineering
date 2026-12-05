"""Deux neurones ReLU avec rétropropagation et vérification numérique."""

from math import isclose

from ai_ml import cross_entropy, sigmoid

# Deux unités cachées. Chaque triplet contient deux poids puis un biais.
# Les trois derniers paramètres décrivent l'unité de sortie.
INITIAL = [0.8, -0.3, 0.2, -0.4, 0.9, 0.2, 0.5, 0.5, -0.25]
DATA = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]


def linear(weights, x):
    return weights[0] * x[0] + weights[1] * x[1] + weights[2]


def forward(weights, x):
    preactivation = (linear(weights[:3], x), linear(weights[3:6], x))
    hidden = tuple(max(0, value) for value in preactivation)
    return preactivation, hidden, linear(weights[6:], hidden)


def loss(weights, x, y):
    return cross_entropy(forward(weights, x)[-1], y)


def gradients(weights, x, y):
    preactivation, hidden, z = forward(weights, x)
    output_gradient = sigmoid(z) - y
    result = []
    for unit, value in enumerate(preactivation):
        hidden_gradient = output_gradient * weights[6 + unit] if value > 0 else 0
        result.extend([hidden_gradient * x[0], hidden_gradient * x[1], hidden_gradient])
    result.extend([output_gradient * hidden[0], output_gradient * hidden[1], output_gradient])
    return result


def check_gradient(weights, x, y):
    dx = 1e-5
    for index, analytic in enumerate(gradients(weights, x, y)):
        plus, minus = weights[:], weights[:]
        plus[index] += dx
        minus[index] -= dx
        numeric = (loss(plus, x, y) - loss(minus, x, y)) / (2 * dx)
        assert isclose(analytic, numeric, abs_tol=1e-5), (index, analytic, numeric)


def main():
    worked = [1, 0, 0, 0, 1, -3, 2, -1, -2]
    assert gradients(worked, (1, 2), 1) == [-1, -2, -1, 0, 0, 0, -0.5, 0, -0.5]
    check_gradient(worked, (1, 2), 1)
    for x, y in DATA:
        check_gradient(INITIAL, x, y)

    weights = INITIAL[:]
    for _ in range(2000):
        batch = [gradients(weights, x, y) for x, y in DATA]
        weights = [value - 0.25 * sum(g) / len(DATA) for value, g in zip(weights, zip(*batch))]
    scores = [sigmoid(forward(weights, x)[-1]) for x, _ in DATA]
    assert [int(p >= 0.5) for p in scores] == [y for _, y in DATA]
    print("Gradients vérifiés et scores XOR :", [round(p, 4) for p in scores])


if __name__ == "__main__":
    main()
