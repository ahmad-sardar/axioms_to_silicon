"""Constructive verification for Bezout's identity, modular inverses, and CRT."""


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1

    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t

    if old_r < 0:
        return -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def mod_inverse(a: int, modulus: int) -> int:
    if modulus <= 1:
        raise ValueError("modulus must exceed 1")
    g, x, _ = extended_gcd(a, modulus)
    if g != 1:
        raise ValueError(f"{a} has no multiplicative inverse modulo {modulus}")
    return x % modulus


def solve_crt(remainders: list[int], moduli: list[int]) -> tuple[int, int]:
    if len(remainders) != len(moduli) or len(moduli) == 0:
        raise ValueError("remainders and moduli must have equal nonzero length")

    product = 1
    for i, m_i in enumerate(moduli):
        if m_i <= 1:
            raise ValueError("each modulus must exceed 1")
        for m_j in moduli[:i]:
            g, _, _ = extended_gcd(m_i, m_j)
            if g != 1:
                raise ValueError(f"moduli {m_i} and {m_j} are not coprime")
        product *= m_i

    total = 0
    for a_i, m_i in zip(remainders, moduli):
        partial = product // m_i
        inv = mod_inverse(partial, m_i)
        total += a_i * partial * inv

    return total % product, product


def verify_sunzi_example() -> None:
    x, mod_prod = solve_crt([2, 3, 2], [3, 5, 7])
    assert (x, mod_prod) == (23, 105)
    for r, m in zip([2, 3, 2], [3, 5, 7]):
        assert x % m == r


if __name__ == "__main__":
    verify_sunzi_example()
