"""Compare border tests with direct block sums in listing coordinates."""
from itertools import product, combinations


def orders(n):
    pairs = list(combinations(range(1, n + 1), 2))
    for choices in product(range(3), repeat=len(pairs)):
        less = {(i, j) if x == 1 else (j, i)
                for (i, j), x in zip(pairs, choices) if x}
        if all((i, k) in less for i, j in less for h, k in less if h == j):
            yield less


def compatible(n, less, borders):
    start = 1
    for end in sorted(borders) + [n]:
        if any((j, i) in less for i, j in combinations(range(start, end + 1), 2)):
            return False
        start = end + 1
    return True


def interval_sum(m, intervals):
    # Intervals are sets of border positions, with indices starting at 1.
    b = {-1: 0, 0: 1}
    for k in range(1, m + 2):
        a = max((min(s) for s in intervals if max(s) < k), default=0)
        b[k] = b[a - 1]
    return (-1)**(m + 1) * (b[m + 1] - b[m])


def check(n):
    ground = set(range(1, n))
    subsets = [set(t) for k in range(n) for t in combinations(sorted(ground), k)]
    total = reversing = zero = local = 0
    for less in orders(n):
        total += 1
        family = [t for t in subsets if compatible(n, less, t)]
        minimal = [t for t in family if not any(u < t for u in family)]
        intervals = [set(range(i, j)) for j, i in less if i < j]
        edges = [s for s in intervals if not any(v < s for v in intervals)]
        assert set().union(*minimal) == set().union(*edges)
        assert [t for t in subsets if all(t & s for s in edges)] == family
        for allowed in family:
            local += 1
            rank = {x: i for i, x in enumerate(sorted(allowed), 1)}
            compressed = [{rank[x] for x in s & allowed} for s in edges]
            direct = sum((-1)**(len(allowed) - len(t)) for t in family if t <= allowed)
            assert interval_sum(len(allowed), compressed) == direct
        if set().union(*minimal) != ground:
            continue
        reversing += 1
        if sum((-1)**(n - 1 - len(t)) for t in family) == 0:
            zero += 1
            assert n == 5 and minimal == [{1, 3}, {2, 3}, {2, 4}]
            assert {(3, 1), (5, 3), (5, 1), (4, 2)} <= less
            assert less <= {(3, 1), (5, 3), (5, 1), (4, 2), (4, 1), (5, 2)}
            print("Strict order with cancellation", sorted(less))
    assert zero == (4 if n == 5 else 0)
    print(n, total, reversing, zero, local)


if __name__ == "__main__":
    print("n orders reversing reversing_with_zero_character compatible_restrictions")
    for n in range(1, 6):
        check(n)
