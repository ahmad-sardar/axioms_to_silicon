+++
title = "Canonical Form and Divisor Structure"
date = 2026-07-09
weight = 4
aliases = ["/axiomstosilicon/mathematics/number-theory/unique-factorization/Canonical Form and Divisor Structure/"]


[extra]
pillar = "math"
track = "Unique Factorization"
status = "Verified"
summary = "Ordered prime-power representation $n = \\prod p_i^{a_i}$, $p$-adic valuation $v_p(n)$, characterization of all divisors via exponent bounds $0 \\le b_i \\le a_i$, and the divisor-count formula $\\tau(n)$."
related = [
  "math/number-theory/unique-factorization/fundamental-theorem-of-arithmetic.md",
  "math/number-theory/unique-factorization/least-common-multiple.md"
]
+++

## Standardizing prime factorizations

[Fundamental Theorem of Arithmetic](@/math/number-theory/unique-factorization/fundamental-theorem-of-arithmetic.md) establishes that the multiset of prime factors of $n$ is unique, though "up to order" still permits different written arrangements such as $2 \cdot 2 \cdot 3$, $2 \cdot 3 \cdot 2$, and $3 \cdot 2 \cdot 2$. Fixing a single canonical order makes the exponent of each prime well-defined and immediately determines both the set of divisors of $n$ and its size.

## Dependency map

```mermaid
graph TD
    UN["FTA uniqueness:<br/>the prime multiset of n is forced"]
    UN --> CF["Canonical form:<br/>n = p1^a1 ... pk^ak,<br/>p1 < ... < pk"]
    CF --> VP["Exponent function v_p(n):<br/>well-defined"]
    CF --> DIV["Divisor description:<br/>d | n iff 0 <= bi <= ai"]
    DIV --> TAU["Divisor count:<br/>tau(n) = prod (ai + 1)"]
    MULT["Recalled: multiplication principle<br/>(independent choices multiply)"] --> TAU
```

Every result rests on FTA uniqueness; the divisor count additionally uses the multiplication principle.

## The canonical form

Grouping equal primes into powers and sorting the distinct primes in increasing order gives a unique representation:
$$360 = 2^3\\, 3^2\\, 5, \qquad 12 = 2^2\\, 3, \qquad 1000 = 2^3\\, 5^3, \qquad 7 = 7^1.$$

{% callout_note() %}
**Definition — Canonical form.**

The canonical form of an integer $n > 1$ is
$$n = p_1^{a_1} p_2^{a_2} \cdots p_k^{a_k}, \qquad p_1 < p_2 < \cdots < p_k \text{ distinct primes}, \quad a_i \ge 1. \tag{1}$$
{% end %}

`Type:` each $p_i$ is prime, each $a_i \in \mathbb{Z}\_{\ge 1}$, and $n \in \mathbb{Z}\_{>1}$.

{% callout_tip() %}
**Theorem — Existence and uniqueness of the canonical form.**

Every $n > 1$ has exactly one canonical form.
{% end %}

**Proof.**

> `Depends-on:` [Fundamental Theorem of Arithmetic](@/math/number-theory/unique-factorization/fundamental-theorem-of-arithmetic.md). Start from any prime factorization (existence), group equal primes into powers, and sort the distinct primes upward. The exponents count multiplicities in the prime multiset, which uniqueness forces, so the primes and exponents in $(1)$ are forced.

{% callout_note() %}
**Definition — The exponent function.**

For a prime $p$, $v_p(n)$ is the exponent of $p$ in the canonical form of $n$, and $v_p(n) = 0$ when $p$ is absent.
{% end %}

`Why-this-form:` $v_p(n)$ is well-defined precisely because the canonical form is unique. Example: $v_2(360) = 3$, $v_3(360) = 2$, $v_5(360) = 1$, $v_7(360) = 0$.

## Which integers divide $n$

For $12 = 2^2\\, 3$, choosing a power of $2$ from $\\{2^0, 2^1, 2^2\\}$ and a power of $3$ from $\\{3^0, 3^1\\}$ produces $1, 2, 4, 3, 6, 12$—all positive divisors of $12$. Exceeding an exponent fails: $2^3 = 8 \nmid 12$ because $12$ has only two factors of $2$.

{% callout_tip() %}
**Theorem — Divisor description.**

The positive divisors of $n = p_1^{a_1} \cdots p_k^{a_k}$ are exactly
$$d = p_1^{b_1} p_2^{b_2} \cdots p_k^{b_k}, \qquad 0 \le b_i \le a_i \text{ for each } i. \tag{2}$$
{% end %}

Proof outline: for the forward direction, the complementary factor $e = \prod p_i^{a_i - b_i}$ is an integer with $d\\,e = n$, so $d \mid n$. For the converse, write $n = d e$, factor both into primes, concatenate, and apply unique factorization to conclude that every prime of $d$ belongs to $\\{p_1, \dots, p_k\\}$ with exponent at most $a_i$.

**Proof.**

> Forward direction.
> $$e = \prod_i p_i^{\\,a_i - b_i} \tag{3}$$
> $$d\\,e = \prod_i p_i^{b_i} \cdot \prod_i p_i^{a_i - b_i} = \prod_i p_i^{\\,b_i + (a_i - b_i)} = \prod_i p_i^{a_i} = n \tag{4}$$
>
> `Definition:` line $(3)$ defines the complementary factor; each exponent $a_i - b_i \ge 0$ because $b_i \le a_i$, so $e \in \mathbb{Z}_{>0}$.
>
> `Algebra:` line $(4)$ adds exponents prime by prime via $p^x p^y = p^{x+y}$, then $b_i + (a_i - b_i) = a_i$, recovering the canonical form of $n$. So $n = d\\,e$ with $e \in \mathbb{Z}$, which is $d \mid n$.
>
> Converse direction.
> $$d \mid n \implies n = d\\,e, \quad e \in \mathbb{Z}_{>0} \tag{5}$$
> $$d = t_1 \cdots t_u, \quad e = w_1 \cdots w_v, \quad \text{all prime} \tag{6}$$
> $$n = t_1 \cdots t_u\\, w_1 \cdots w_v \tag{7}$$
>
> `Definition:` line $(5)$ is the meaning of $d \mid n$.
>
> `Depends-on:` line $(6)$ applies existence to factor $d$ and $e$ into primes.
>
> `Algebra:` line $(7)$ substitutes into $n = d e$, concatenating the two prime lists.
>
> `Depends-on:` by [Fundamental Theorem of Arithmetic](@/math/number-theory/unique-factorization/fundamental-theorem-of-arithmetic.md) uniqueness, the multiset in $(7)$ equals the canonical multiset of $n$, so every prime $t_j$ of $d$ is one of the $p_i$, and the count $b_i$ of copies of $p_i$ inside $d$ satisfies $0 \le b_i \le a_i$. Collecting $d$'s primes into powers gives the form $(2)$. $\blacksquare$
>
> `Type:` uniqueness at $(7)$ ensures $d$ carries no prime outside $\\{p_1, \dots, p_k\\}$ and no exponent exceeding $a_i$.

## How many integers divide $n$

For $12 = 2^2\\, 3$, the exponent of $2$ has $3$ choices ($\\{0,1,2\\}$) and the exponent of $3$ has $2$ choices ($\\{0,1\\}$), giving $3 \times 2 = 6$ divisors. For $360 = 2^3\\, 3^2\\, 5$, the choices are $4, 3, 2$, giving $4 \times 3 \times 2 = 24$ divisors.

{% callout_tip() %}
**Theorem — Divisor count.**

Writing $\tau(n)$ for the number of positive divisors of $n = p_1^{a_1} \cdots p_k^{a_k}$,
$$\tau(n) = (a_1 + 1)(a_2 + 1) \cdots (a_k + 1). \tag{8}$$
{% end %}

**Proof.**

> `Depends-on:` the multiplication principle: an object built by $k$ independent choices offering $n_1, \dots, n_k$ options has $n_1 \cdots n_k$ forms.
>
> `Theorem:` by the divisor description $(2)$, each divisor is a tuple $(b_1, \dots, b_k)$ with $b_i \in \\{0, 1, \dots, a_i\\}$, which has $a_i + 1$ values. Distinct tuples give distinct divisors, because equal products would violate canonical uniqueness. So divisors correspond one-to-one with exponent tuples, and the count is $\prod_i (a_i + 1)$. $\blacksquare$

`Type:` uniqueness is also needed so distinct exponent tuples produce distinct divisors; without it, multiple tuples could represent the same integer and overcount.

## Computation

By hand, trial division tests primes $2, 3, 5, \dots$ in order, dividing out each factor completely and stopping once the candidate exceeds $\sqrt{n}$; any remaining value greater than $1$ is prime. For $84$: $84/2 = 42$, $42/2 = 21$ ($2^2$), $21/3 = 7$ ($3^1$), then $5^2 = 25 > 7$, leaving $7$ prime and $84 = 2^2\\, 3\\, 7$.

```python
from math import isqrt


def factorize(n: int) -> dict[int, int]:
    """Return the canonical prime factorization of n > 1 as {prime: exponent}.

    Trial division up to the exact integer square-root bound. A composite n is
    caught by its smallest prime factor, which is at most sqrt(n), so testing
    candidates up to isqrt(n) is correct and sufficient.
    """
    factors: dict[int, int] = {}
    d = 2
    while d <= isqrt(n):          # exact integer bound; see Round-off tag below
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:                     # surviving remainder is prime
        factors[n] = factors.get(n, 0) + 1
    return factors
```

`Round-off:` computing the loop bound as `int(math.sqrt(n))` stores $\sqrt{n}$ as a nearby float and can land one below the true value for large $n$, missing a factor. `math.isqrt(n)` returns the exact integer floor, so it never misses.
`Conditioning:` trial division takes $O(\sqrt{n})$ divisions, worst when $n$ is a product of two large primes of comparable size. That exponential cost in the bit-length of $n$ underlies RSA security.

## Summary

`For:` assigns each $n > 1$ a unique representation, making $v_p(n)$ well-defined and reducing divisibility to exponent inequalities.

`Assumes:` [Fundamental Theorem of Arithmetic](@/math/number-theory/unique-factorization/fundamental-theorem-of-arithmetic.md) uniqueness (for canonical form uniqueness, the converse at $(7)$, and injectivity of the tuple-to-divisor map).

`Produces:` the canonical form $(1)$, the $p$-adic exponent $v_p(n)$, the divisor criterion $(2)$, and the divisor count $\tau(n) = \prod (a_i + 1)$ in $(8)$.

`Pattern-match:` use $a \mid b \iff v_p(a) \le v_p(b)$ for all primes $p$ whenever comparing divisibility, counting divisors, or analyzing prime powers.
