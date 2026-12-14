"""Finite checks for Power_Law_Progress.tex. Run with python3 verify_progress.py.

These deterministic calculations test identities and small cases, not limits.
No third-party packages or input files are needed.
"""

from fractions import Fraction as Q
from itertools import product
from math import exp, fsum, isqrt, log, pi, sin


def close(x, y, tol=2e-11):
    if abs(x - y) > tol * max(1, abs(x), abs(y)):
        raise AssertionError((x, y))


def discrete_filter():
    # Section 3, exact rational arithmetic for the coefficient identities.
    n = 40
    f = [Q(1, j + 1) for j in range(n)]
    z = [Q((7*i) % 13 - 6, 7) for i in range(n)]
    a = Q(5, 17)
    for rho in (Q(1, 50), Q(2, 3), Q(5)):
        b, p, t = [], [], []
        for j in range(n):
            b.append((f[j] - rho * sum(f[j-i]*b[i] for i in range(j))) / (1+rho))
            p.append(sum(f[j-i]*(z[i]+a) for i in range(j+1)))
            t.append(z[j]+rho*p[j])
            assert p[j] == sum(b[j-i]*(t[i]+a) for i in range(j+1))
            assert 0 < b[j] <= f[j]
            if j:
                assert b[j] <= b[j-1]
            if j >= 2:
                assert b[j]-2*b[j-1]+b[j-2] >= 0
    print("Discrete filter: 120 exact identities and shape checks passed")


def prefix_mixture():
    # Section 13, the prefix-mixture identity for nonincreasing rows.
    for n in (2, 3, 17, 135):
        for q in (0, 0.1, 0.5, 0.99, 1):
            weights = [r**(-q) for r in range(1, n+1)]
            weights = [x / fsum(weights) for x in weights] + [0]
            mix = [(j+1)*(weights[j]-weights[j+1]) for j in range(n)]
            close(fsum(mix), 1)
            for r in range(n):
                close(fsum(mix[j]/(j+1) for j in range(r, n)), weights[r])
    print("Prefix mixture: 20 rows passed")


def harmonic_envelope():
    # Section 13.1. Check the decreasing majorant on both the random
    # prefix length and its random lag. This exercises the endpoint power.
    n = 2**15
    harmonic = fsum(1 / r for r in range(1, n+1))
    for eps in (.65, .8, .95):
        m = int(exp(-6) * n**eps)
        assert m >= 1
        envelope = [min(1, (m / r)**.25) for r in range(1, n+1)]
        worst = fsum(g / r for r, g in enumerate(envelope, 1)) / harmonic
        assert worst <= (5 + log(m)) / log(n) < eps
        for q in (0, .5, .9999, 1):
            raw = [r**(-q) for r in range(1, n+1)] + [0]
            total = fsum(raw)
            lag = fsum(x*g for x, g in zip(raw, envelope)) / total
            prefix = fsum((i+1)*(raw[i]-raw[i+1])*g
                          for i, g in enumerate(envelope)) / total
            assert prefix <= lag + 1e-12 and lag <= worst + 1e-12
    print("Harmonic envelope: 12 comparisons passed")


def check_outward_rounding():
    # A separate unrounded recursion on tuples ordered newest first.
    # Use exact fractions for the transition enclosures and for every step.
    from certify_critical import UNIT, rows, terminal_bounds, zeta_bounds
    memory, steps = 4, 9
    _, zhi = zeta_bounds()
    words = list(product((0, 1), repeat=memory))
    for floor in (UNIT, 99*UNIT//100):
        bounds = list(rows(memory, zhi, floor))
        lo, hi, _ = terminal_bounds(memory, steps, floor)
        for choose, rounded in ((min, lo), (max, hi)):
            values = {w: Q(w[0]) for w in words}
            for _ in range(steps):
                new = {}
                for w in words:
                    index = sum(bit << pos for pos, bit in enumerate(w))
                    a, b = (values[(bit,) + w[:-1]] for bit in (0, 1))
                    new[w] = choose(a + Q(p, UNIT)*(b-a) for p in bounds[index])
                values = new
            exact = choose(values.values()) * UNIT
            assert choose(exact, rounded) == rounded
            assert abs(exact - rounded) < steps
        assert lo + hi == UNIT  # Reflection symmetry of the response.
    print("Critical certificate: rounded bounds enclose both exact small-case endpoints")


def forced_counts():
    # Direct enumeration, independent of the rank couplings in Section 5.
    # A three-bit deterministic old history and fresh two-point weights.
    marks = [(0.05, 0.35), (1.0, 0.65)]
    length = 6
    results = []
    for k, slope, old in product((1.01, 1.25, 1.5, 2.2), (2, 40, 300), product((0, 1), repeat=3)):
        kernel = [(r+1)**(-k) for r in range(length+3)]
        past = list(zip(old, (0.08, 1.0, 0.33)))

        def expected_totals(forced):
            totals = [0.0]*length

            def visit(j, count, mass):
                if j == 0:
                    p = float(forced)
                else:
                    terms = [w*kernel[r] for r, (_, w) in enumerate(reversed(past))]
                    x = fsum(a*b for a, (b, _) in zip(terms, reversed(past))) / fsum(terms)
                    p = 0.02 + 0.96/(1+exp(slope*(x-0.4)))
                totals[j] += mass * (count + p)
                if j+1 == length:
                    return
                for bit, chance in ((0, 1-p), (1, p)):
                    if not chance:
                        continue
                    for w, prob in marks:
                        past.append((bit, w))
                        visit(j+1, count+bit, mass*chance*prob)
                        past.pop()

            visit(0, 0, 1.0)
            return totals

        for x, y in zip(expected_totals(1), expected_totals(0)):
            results.append(x-y)
    assert min(results) >= -1e-10 and max(results) <= 1+1e-10
    print(f"Forced counts: {len(results)} cases, observed differences [{min(results):.6f}, {max(results):.6f}]")


def erased_likelihood():
    # Section 11, enumerate every string and compare the modified likelihood
    # with its claimed product conditional on the complementary bits.
    n = 9
    selected = (0, 3, 6)
    other = tuple(i for i in range(n) if i not in selected)
    marks = (1, .1, .55, .7, .08, 1, .25, .8, .54)
    count = 0
    for k in (1.05, 1.5):
        law = {}
        for bits in product((0, 1), repeat=n):
            pr = 1.0
            for t in range(n):
                last = max(i for i in selected if i <= t)
                # Old bit 1 of weight 1 is always present. Denominators are unchanged.
                top = bottom = (t+1)**(-k)
                for i in range(t):
                    w = marks[i]*(t-i)**(-k)
                    bottom += w
                    if i not in selected or i >= last:
                        top += w*bits[i]
                p = .5 + .38*sin(7*pi*top/bottom)
                pr *= p if bits[t] else 1-p
            key = tuple(bits[i] for i in other)
            law.setdefault(key, {})[tuple(bits[i] for i in selected)] = pr
        close(fsum(fsum(d.values()) for d in law.values()), 1)
        for row in law.values():
            total = fsum(row.values())
            marg = [fsum(m for b, m in row.items() if b[i])/total for i in range(len(selected))]
            for b, m in row.items():
                prob = 1
                for x, p in zip(b, marg):
                    prob *= p if x else 1-p
                close(m/total, prob)
                count += 1
    print(f"Erased likelihood: {count} conditional probabilities verified")


def critical_example():
    # Round all 100 terms down. Use the classical upper bound pi < 22/7.
    scale = 10**12
    zeta_lower = Q(sum(isqrt(scale**2 // r**3) for r in range(1, 101)), scale)
    ratio = (Q(1, 5)*2*Q(22, 7)/zeta_lower)**2 / Q(6, 25)
    assert ratio < Q(1132, 1000)
    print("Critical sinusoid: certified upper bound 1.132 < 2")


if __name__ == "__main__":
    discrete_filter()
    prefix_mixture()
    harmonic_envelope()
    check_outward_rounding()
    forced_counts()
    erased_likelihood()
    critical_example()
