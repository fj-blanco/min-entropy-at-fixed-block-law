from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from itertools import product
from math import log2, isclose
from functools import reduce
from operator import mul


def law(words, weights, r):
    size = len(words[0])
    number = (r + 2 * size - 1) // size
    joint, phase = Counter(), {}
    for pick in product(range(len(words)), repeat=number):
        text = "".join(words[i] for i in pick)
        mass = reduce(mul, (weights[i] for i in pick), Q(1, size))
        for shift in range(size):
            w = text[shift : shift + r]
            assert shift == phase.setdefault(w, shift)
            joint[w, text[shift + r]] += mass
    assert sum(joint.values()) == 1
    pi, incoming = Counter(), Counter()
    for (w, c), mass in joint.items():
        pi[w] += mass
        incoming[w[1:] + c] += mass
    assert pi == incoming
    cond = {e: mass / pi[e[0]] for e, mass in joint.items()}
    return pi, cond


def test(payloads, k, marker):
    words = [marker + x for x in payloads]
    ell = len(words[0])
    assert len(set(map(len, words))) == 1
    weights = (Q(1, 2), Q(1, 3), Q(1, 6))
    r = 2 * ell + k
    pi, cond = law(words, weights, r)
    _, cond2 = law(words, weights, r + ell)
    for (w, c), mass in cond2.items():
        assert mass == cond[w[-r:], c]
    actual, expected = Counter(), Counter()
    for w, mass in pi.items():
        actual[w[-k:]] += mass
    for word, mass in zip(words, weights):
        for j in range(ell):
            expected[(word + word)[j : j + k]] += mass / ell
    assert actual == expected
    h = -sum(float(pi[w] * p) * log2(p) for (w, c), p in cond.items())
    assert isclose(h, -sum(float(p) * log2(p) for p in weights) / ell)
    value = {w: Q(1) for w in pi}
    for _ in range(ell):
        last = value
        value = defaultdict(Q)
        for (w, c), prob in cond.items():
            value[w] = max(value[w], prob * last[w[1:] + c])
    for w in pi:
        if w.endswith(tuple(words)):
            assert value[w] == max(weights)
    dist = dict.fromkeys(pi, 0)
    todo = deque(pi)
    while todo:
        w = todo.popleft()
        for c in "01":
            v = c + w[:-1]
            if v not in dist:
                dist[v] = dist[w] + 1
                todo.append(v)
    assert len(dist) == 2**r
    for w, d in dist.items():
        if d:
            assert min(dist[w[1:] + c] for c in "01") == d - 1
    print(
        f"k={k}, L={ell}, memory={r}, {len(pi)} recurrent and {len(dist) - len(pi)} transient, longest exit={max(dist.values())}"
    )


if __name__ == "__main__":
    test(["01", "10", "11"], 1, "1001")
    test(["010", "100", "110"], 2, "100010")
