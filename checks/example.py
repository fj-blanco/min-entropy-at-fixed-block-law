from decimal import Decimal as D, getcontext

getcontext().prec = 50
LOG2 = D(2).ln()
TOL = D("1e-40")
HALF = D("0.5")
R = 8
LENGTH = 128
N = 2**R
MASK = N - 1


def entropy(p):
    return -(p * p.ln() + (1 - p) * (1 - p).ln()) / LOG2


def check(b, exponent):
    p = D(2) ** (-b)
    target = D("0.99")
    lo, hi = HALF, p
    h = entropy(p)
    assert h < target < (h + 127) / 128
    for _ in range(150):
        q = (lo + hi) / 2
        if (h + 127 * entropy(q)) / 128 > target:
            lo = q
        else:
            hi = q

    rows = []
    incoming = [D(0)] * N
    for state in range(N):
        oldest = state >> (R - 1)
        copy = p if state % (N // 2) == 0 else q
        row = []
        for new in (0, 1):
            prob = copy if new == oldest else 1 - copy
            successor = ((state << 1) | new) & MASK
            incoming[successor] += prob
            row.append((successor, prob))
        rows.append(row)
    assert all(abs(mass - 1) < TOL for mass in incoming)
    rate = sum(entropy(row[0][1]) for row in rows) / N
    assert abs(rate - target) < TOL
    assert all(0 < prob <= p for row in rows for _, prob in row)
    assert rows[0][0] == (0, p)

    value = [D(1)] * N
    for _ in range(LENGTH - R):
        value = [max(prob * value[j] for j, prob in row) for row in rows]
    best = max(value) / N
    assert abs(best * D(2) ** exponent - 1) < TOL and best == value[0] / N

    pair = {(a, c): D(0) for a in (0, 1) for c in (0, 1)}
    for state, row in enumerate(rows):
        for successor, prob in row:
            pair[state & 1, successor & 1] += prob / N
    t = {(a, c): pair[a, c] / (pair[a, 0] + pair[a, 1]) for a, c in pair}
    p0 = pair[0, 0] + pair[0, 1]
    candidates = [
        p0 * t[0, 0] ** 127,
        p0 * t[0, 1] ** 64 * t[1, 0] ** 63,
        p0 * t[0, 1] * t[1, 1] ** 126,
        (1 - p0) * t[1, 0] * t[0, 0] ** 126,
        (1 - p0) * t[1, 0] ** 64 * t[0, 1] ** 63,
        (1 - p0) * t[1, 1] ** 127,
    ]
    assert all(abs(x - D(1) / 4) < TOL for x in pair.values())
    assert abs(max(candidates) * D(2) ** LENGTH - 1) < TOL
    per_sample = min(-max(candidates).ln() / LOG2 / LENGTH, D(1))
    assert abs(per_sample - 1) < TOL

    # Success probability of the best next-bit guess given the context.
    predict = sum(max(prob for _, prob in row) for row in rows) / N
    print(
        f"b={b}  p={p:.10f}  q={q:.10f}  Shannon={rate:.10f}  "
        f"next-bit guess = {predict:.4f}  "
        f"block min-entropy({LENGTH}) = {exponent} bits  "
        f"Markov estimate = {per_sample:.0f} bit/sample ({LENGTH} bits per block)"
    )
    return predict


if __name__ == "__main__":
    first = check(D("0.01"), D("9.2"))
    second = check(D("0.8"), D("104"))
    assert first < second  # the first source is harder to predict bit by bit
