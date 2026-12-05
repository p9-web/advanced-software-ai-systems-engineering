"""Recherche A* sur le graphe de l'atelier et inférence Horn."""

from heapq import heappop, heappush
from itertools import count

GRAPH = {
    "S": [("A", 2), ("B", 1)],
    "A": [("G", 3)],
    "B": [("G", 9), ("A", 1)],
    "G": [],
}


def search(graph, start, goal, heuristic):
    sequence = count()
    frontier = [(heuristic(start), next(sequence), 0, start)]
    best = {start: 0}
    previous = {}
    expanded = 0
    while frontier:
        _, _, cost, current = heappop(frontier)
        if cost != best[current]:
            continue
        expanded += 1
        if current == goal:
            path = [current]
            while path[-1] != start:
                path.append(previous[path[-1]])
            return cost, path[::-1], expanded
        for neighbor, step in graph.get(current, ()):
            if step < 0:
                raise ValueError("Les arcs doivent avoir un coût non négatif.")
            candidate = cost + step
            if candidate < best.get(neighbor, float("inf")):
                best[neighbor] = candidate
                previous[neighbor] = current
                heappush(frontier, (candidate + heuristic(neighbor), next(sequence), candidate, neighbor))
    return None


def closure(facts, rules):
    known = set(facts)
    justifications = {}
    while True:
        newly_known = {
            conclusion: premises
            for premises, conclusion in rules
            if premises <= known and conclusion not in known
        }
        if not newly_known:
            return known, justifications
        known.update(newly_known)
        justifications.update(newly_known)


def main():
    lower_bound = {"S": 5, "A": 3, "B": 4, "G": 0}
    result = search(GRAPH, "S", "G", lower_bound.__getitem__)
    assert result[0] == search(GRAPH, "S", "G", lambda _: 0)[0] == 5
    assert search(GRAPH, "G", "S", lambda _: 0) is None
    high_estimate = {"S": 0, "A": 100, "B": 0, "G": 0}
    assert search(GRAPH, "S", "G", high_estimate.__getitem__)[0] == 10

    rules = [
        ({"sur_site", "inspection_valide"}, "disponible"),
        ({"disponible", "personnel_habilite"}, "reservable"),
    ]
    facts = {"sur_site", "inspection_valide", "personnel_habilite"}
    known, justifications = closure(facts, rules)
    assert "reservable" in known
    assert "reservable" not in closure(facts - {"inspection_valide"}, rules)[0]
    print("A*, coût et parcours :", result)
    print("Prémisses de réservabilité :", sorted(justifications["reservable"]))


if __name__ == "__main__":
    main()
