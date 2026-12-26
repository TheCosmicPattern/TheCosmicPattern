"""Independent finite games for RESEARCH.md, 'Can one schedule serve both?'.

Run python3 -I tools/check_joint_readings.py. No imports from other verifiers.
A column is a label one may read. A row is an attainable complete record.
"""
from functools import lru_cache
from itertools import combinations, product
from collections import Counter


def require(condition, case):
    if not condition:
        raise AssertionError(case)


def subsets(items):
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def costs(rows):
    """Solve both games from actual answers, without cut or rank tests."""
    rows = tuple(rows)
    places = tuple(range(len(rows[0])))
    require(len(set(rows)) == len(rows), "full records collide")
    fixed = next(len(s) for s in subsets(places)
                 if len({tuple(row[i] for i in s) for row in rows}) == len(rows))

    @lru_cache(None)
    def play(family):
        if len(family) == 1:
            return 0
        best = len(places) + 1
        for i in places:
            groups = {}
            for j in family:
                groups.setdefault(rows[j][i], []).append(j)
            if len(groups) > 1:
                best = min(best, 1 + max(play(tuple(g)) for g in groups.values()))
        return best

    return fixed, play(tuple(range(len(rows))))


def connected(edges, start=0):
    reached = {start}
    for _ in range(3):
        for u, v in edges:
            if u in reached or v in reached:
                reached.update((u, v))
    return reached


def trees(edges):
    return [t for t in combinations(edges, 3) if len(connected(t)) == 4]


def flow(tree, edges):
    # Each nonroot injects one. Compute the cut sum at the tail of each edge.
    demand = (-3, 1, 1, 1)
    return tuple(sum(demand[v] for v in connected(set(tree) - {e}, e[0]))
                 if e in tree else 0 for e in edges)


def graph_games():
    complete = tuple(combinations(range(4), 2))
    counts = Counter()
    for edges in subsets(complete):
        routes = trees(edges)
        if not routes:
            continue
        flows = [flow(t, edges) for t in routes]
        heights = [tuple(h[u] - h[v] for u, v in edges)
                   for h in product((0,), (0, 1), (0, 1), (0, 1))]
        paired = [tuple(zip(h, f)) for h, f in product(heights, flows)]
        # Independent structural prediction. A forest extends to a tree.
        valid = [s for s in subsets(edges) if len(connected(s)) == 4
                 and any(set(edges).difference(s) <= set(t) for t in routes)]
        optimum = min(map(len, valid))
        counts[optimum] += 1
        for records, expected in ((flows, len(edges)-3), (heights, 3), (paired, optimum)):
            require(costs(records) == (expected, expected), (edges, expected))
        if edges == complete:
            require(len(routes) == 16 and len(valid) == 12 + 15 + 6 + 1, valid)
            require(all(sorted(sum(v in e for e in s) for v in range(4)) == [1,1,2,2]
                        for s in valid if len(s) == 3), "a nonpath succeeded")
    require(counts == {3: 38}, counts)
    print("38 connected labelled four-vertex graphs, three targets each, 12 optimal K4 paths")


def dense_core():
    # K5 with a pendant edge. Enumerate every schedule by a separate union test.
    edges = tuple(combinations(range(5), 2)) + ((4, 5),)

    def rank(selected):
        parts = list(range(6))
        for u, v in selected:
            a, b = parts[u], parts[v]
            parts = [a if x == b else x for x in parts]
        return 6 - len(set(parts))

    feasible = []
    for s in subsets(edges):
        hidden = set(edges).difference(s)
        if rank(s) == 5 and rank(hidden) == len(hidden):
            feasible.append(s)
    require(min(map(len, feasible)) == 7, "dense core")
    print("K5 plus pendant edge, all 2048 schedules, joint minimum 7")


def hamming_games():
    # Columns are the nonzero three-bit vectors. Build each inverse by XOR.
    rows = []
    for basis in combinations(range(1, 8), 3):
        lookup = {}
        for selected in subsets(basis):
            syndrome = 0
            for i in selected:
                syndrome ^= i
            lookup[syndrome] = selected
        if len(lookup) == 8:
            rows.append(tuple(tuple(int(i in lookup[s]) for s in (1, 2, 4))
                              for i in range(1, 8)))
    require(len(rows) == 28, "bases")
    require(costs(rows) == (4, 4), "whole channel records")
    require(costs([tuple(int(any(bits)) for bits in row) for row in rows]) == (6, 6),
            "membership readings")
    print("28 Hamming bases, whole records 4/4, membership alone 6/6 (fixed/adaptive)")


def restricted_family():
    # Only four of eight binary heights on a rooted star can occur.
    rows = [(a, b if not a else 0, b if a else 0) for a, b in product(range(2), repeat=2)]
    require(costs(rows) == (3, 2), "correlated heights")
    print("Restricted star heights, fixed 3, adaptive 2")


if __name__ == "__main__":
    graph_games()
    dense_core()
    hamming_games()
    restricted_family()
