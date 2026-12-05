"""Évaluation appariée avec bootstrap d'appareils synthétiques."""

from math import isclose
from random import Random
from statistics import mean, quantiles

from ai_ml import brier


def bootstrap_mean(differences, rng, replications=4000):
    means = [
        mean(rng.choices(differences, k=len(differences)))
        for _ in range(replications)
    ]
    percentiles = quantiles(means, n=40, method="inclusive")
    return percentiles[0], percentiles[-1]


def main():
    assert isclose(brier([0.8, 0.3, 0.6, 0.1], [1, 0, 0, 0]), 0.125)
    rng = Random(573)
    differences = [rng.gauss(6, 8) for _ in range(50)]
    lower, upper = bootstrap_mean(differences, rng)
    assert lower < mean(differences) < upper
    assert bootstrap_mean([3, 3, 3], rng) == (3, 3)
    print(f"Gain moyen : {mean(differences):.2f} (intervalle percentile [{lower:.2f}, {upper:.2f}]).")
    print("Décision simulée :", "promotion" if lower > 5 else "maintien de la baseline")


if __name__ == "__main__":
    main()
