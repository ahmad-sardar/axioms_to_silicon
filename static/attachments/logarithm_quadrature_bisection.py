"""Numerical verification of the non-circular integral construction of ln and exp.

Implements ln(x) = integral_1^x (1/t) dt via composite Simpson quadrature
and exp(y) as the unique bisection root of ln(x) - y = 0.
"""

import math


def simpson_ln(x: float, panels: int) -> float:
    if x <= 0.0:
        raise ValueError("x must be strictly positive")
    if panels <= 0 or panels % 2 != 0:
        raise ValueError("panels must be a positive even integer")
    if x == 1.0:
        return 0.0

    h = (x - 1.0) / panels
    total = 1.0 + (1.0 / x)
    for k in range(1, panels):
        t = 1.0 + k * h
        weight = 4.0 if k % 2 == 1 else 2.0
        total += weight * (1.0 / t)
    return (h / 3.0) * total


def bisection_exp(y: float, panels: int, steps: int) -> float:
    if steps <= 0:
        raise ValueError("steps must be positive")
    ln2 = simpson_ln(2.0, panels)
    power = int(math.ceil(abs(y) / ln2)) + 1
    low = 2.0 ** (-power)
    high = 2.0 ** power

    for _ in range(steps):
        mid = 0.5 * (low + high)
        if simpson_ln(mid, panels) < y:
            low = mid
        else:
            high = mid
    return 0.5 * (low + high)


def verify_identities() -> None:
    panels = 6000
    steps = 64

    a = 2.75
    b = 3.40
    lhs = simpson_ln(a * b, panels)
    rhs = simpson_ln(a, panels) + simpson_ln(b, panels)
    assert abs(lhs - rhs) < 1e-12, f"Homomorphism residual too large: {abs(lhs - rhs)}"

    e_est = bisection_exp(1.0, panels, steps)
    assert abs(e_est - math.e) < 1e-12, f"Euler constant residual too large: {abs(e_est - math.e)}"


if __name__ == "__main__":
    verify_identities()
