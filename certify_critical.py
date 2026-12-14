"""Rigorous finite outer bounds at k = 3/2 for weights in [w,1].

The default response is h(x) = clip(1/2 + 2(x-1/2), 1/10, 9/10).
All rounding is outward, using integer arithmetic. No external libraries.
See the finite certificate after Theorem 10 in Power_Law_Progress.tex.
"""

from math import isqrt

UNIT = 10**12
FLOOR = UNIT // 10
LIP = 2


def ceil_div(x, y):
    return -(-x // y)


def power_floor(r):
    """Floor of UNIT * r**(-3/2) without floats."""
    return isqrt(UNIT**2 // r**3)


def zeta_bounds(root=100):
    """Enclose UNIT times zeta(3/2) with integrals on the remaining tail."""
    n = root**2
    lo = sum(power_floor(i) for i in range(1, n+1))
    # 2/sqrt(n+1) >= 2/(root+1) and 2/sqrt(n) = 2/root.
    return lo + 2*UNIT // (root+1), lo + n + ceil_div(2*UNIT, root)


def feedback_range(low, high):
    """Enclose UNIT * h(x) when UNIT * x lies in [low, high]."""
    def clip(z):
        return max(FLOOR, min(UNIT-FLOOR, 2*z - UNIT//2))
    return clip(low), clip(high)


def rows(memory, zeta_hi, weight_floor):
    # Each a is a lower bound on UNIT times the normalized lag coefficient.
    # W_i >= weight_floor/UNIT and B <= zeta(3/2).
    a = [weight_floor * power_floor(j) // zeta_hi for j in range(1, memory+1)]
    denominator_error = UNIT - sum(a)
    for state in range(1 << memory):
        low = sum(w for j, w in enumerate(a) if (state >> j) & 1)
        yield feedback_range(low, low + denominator_error)


def terminal_bounds(memory, steps, weight_floor=UNIT):
    """Bound any attainable terminal success rate, even for adaptive rows."""
    zlo, zhi = zeta_bounds()
    assert 0 < weight_floor <= UNIT
    transitions = list(rows(memory, zhi, weight_floor))
    mask = len(transitions)-1
    low = high = [(i & 1)*UNIT for i in range(mask+1)]
    for _ in range(steps):
        new_low, new_high = [], []
        for i, (p, q) in enumerate(transitions):
            zero = (i << 1) & mask
            one = zero | 1
            d = low[one] - low[zero]
            new_low.append(low[zero] + min(p*d, q*d)//UNIT)
            d = high[one] - high[zero]
            new_high.append(high[zero] + ceil_div(max(p*d, q*d), UNIT))
        low, high = new_low, new_high
    lower, upper = min(low), max(high)
    # Use E(W)^2 E(B^(-2)) <= 1/(w*zeta)^2, with w = weight_floor/UNIT.
    left = (LIP * (upper-lower) * UNIT**2)**2
    right = 2*FLOOR*(UNIT-FLOOR)*(weight_floor*zlo)**2
    return lower, upper, left < right


def scaled(x):
    return f"{x//UNIT}.{x%UNIT:012d}"


if __name__ == "__main__":
    print("zeta interval", *(scaled(z) for z in zeta_bounds()))
    for memory in (6, 8, 10, 12):
        lo, hi, ok = terminal_bounds(memory, 128)
        print(f"m={memory:2}, t=128, [{scaled(lo)}, {scaled(hi)}], "
              f"width {scaled(hi-lo)}, {'certified' if ok else 'inconclusive'}")

    lo, hi, ok = terminal_bounds(12, 128, 99*UNIT//100)
    print(f"W in [0.99,1], m=12, t=128, [{scaled(lo)}, {scaled(hi)}], "
          f"width {scaled(hi-lo)}, {'certified' if ok else 'inconclusive'}")
