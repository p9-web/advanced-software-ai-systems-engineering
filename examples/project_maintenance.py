"""Time-separated synthetic classification, baseline and uncertainty."""
import math
import random
import statistics
from dataclasses import dataclass


@dataclass(frozen=True)
class Observation:
    week: int
    equipment: int
    temperature: float
    vibration: float
    failure_next_week: bool


def generate(seed=2026, weeks=36, machines=16):
    rng = random.Random(seed)
    rows = []
    for week in range(weeks):
        for equipment in range(machines):
            temperature = rng.gauss(55 + (week >= 24) * 3, 7)
            vibration = rng.gauss(2 + (equipment % 4) / 4, 0.65)
            probability = min(0.85, max(0.02, (temperature - 52) / 110 + (vibration - 2) / 7))
            rows.append(Observation(week, equipment, temperature, vibration, rng.random() < probability))
    return rows


def split(rows):
    # Weeks 17 and 24 are excluded so the one-week labels mature before reuse.
    return (
        [row for row in rows if row.week < 17],
        [row for row in rows if 18 <= row.week < 24],
        [row for row in rows if row.week >= 25],
    )



@dataclass(frozen=True)
class LogisticModel:
    means: tuple[float, float]
    scales: tuple[float, float]
    weights: tuple[float, float]
    intercept: float

    def probability(self, row):
        z = self.intercept + sum(
            weight * (value - mean) / scale
            for weight, value, mean, scale in zip(
                self.weights, (row.temperature, row.vibration), self.means, self.scales
            )
        )
        return logistic(z)


def logistic(z):
    if z >= 0:
        return 1 / (1 + math.exp(-z))
    exponential = math.exp(z)
    return exponential / (1 + exponential)


def fit_logistic(training, iterations=500, rate=0.1):
    columns = tuple(zip(*((row.temperature, row.vibration) for row in training)))
    means = tuple(statistics.mean(column) for column in columns)
    scales = tuple(statistics.pstdev(column) or 1.0 for column in columns)
    features = [
        ((row.temperature - means[0]) / scales[0], (row.vibration - means[1]) / scales[1])
        for row in training
    ]
    weight_t = weight_v = bias = 0.0
    for _ in range(iterations):
        gradient_t = gradient_v = gradient_bias = 0.0
        for (temperature, vibration), row in zip(features, training):
            error = logistic(bias + weight_t * temperature + weight_v * vibration) - row.failure_next_week
            gradient_t += temperature * error
            gradient_v += vibration * error
            gradient_bias += error
        step = rate / len(training)
        weight_t -= step * gradient_t
        weight_v -= step * gradient_v
        bias -= step * gradient_bias
    return LogisticModel(means, scales, (weight_t, weight_v), bias)

def classify(row, threshold):
    return (row.temperature - 52) / 110 + (row.vibration - 2) / 7 >= threshold


def cost(rows, threshold, prediction=classify):
    return sum(
        1 if prediction(row, threshold) else 10 * row.failure_next_week
        for row in rows
    )


def select_threshold(validation, prediction=classify):
    return min((0.08, 0.12, 0.16, 0.22), key=lambda threshold: cost(validation, threshold, prediction))


def metrics(rows, threshold, predict=classify):
    tp = fp = tn = fn = 0
    for row in rows:
        prediction = predict(row, threshold)
        actual = row.failure_next_week
        tp += prediction and actual
        fp += prediction and not actual
        tn += not prediction and not actual
        fn += not prediction and actual
    return {"tp": tp, "fp": fp, "tn": tn, "fn": fn, "cost": cost(rows, threshold, predict)}


def comparison_interval(test, threshold, seed=74, draws=999):
    """Paired bootstrap by whole weeks for mean cost delta per observation."""
    blocks = []
    for week in sorted({row.week for row in test}):
        group = [row for row in test if row.week == week]
        blocks.append((cost(group, threshold) - cost(group, float("inf")), len(group)))
    rng = random.Random(seed)
    deltas = []
    for _ in range(draws):
        sample = rng.choices(blocks, k=len(blocks))
        deltas.append(sum(delta for delta, _ in sample) / sum(count for _, count in sample))
    deltas.sort()
    return deltas[int(0.025 * draws)], deltas[int(0.975 * draws)]


if __name__ == "__main__":
    train, validation, test = split(generate())
    threshold = select_threshold(validation)
    print("Taille train/validation/test", len(train), len(validation), len(test))
    print("Seuil", threshold)
    print("Test", metrics(test, threshold))
    print("Politique sans inspection", metrics(test, float("inf")))
    print("Politique tout inspecter", metrics(test, float("-inf")))
    print("IC bootstrap du coût différentiel", comparison_interval(test, threshold))
    model = fit_logistic(train)

    def learned_policy(row, cutoff):
        return model.probability(row) >= cutoff

    learned_threshold = select_threshold(validation, learned_policy)
    print("Seuil logistique", learned_threshold)
    print("Test logistique", metrics(test, learned_threshold, learned_policy))
