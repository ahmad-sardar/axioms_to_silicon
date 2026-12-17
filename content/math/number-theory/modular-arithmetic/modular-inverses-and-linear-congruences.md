+++
title = "Modular Inverses and Linear Congruences"
date = 2026-07-17
weight = 2
aliases = ["/axiomstosilicon/mathematics/number-theory/modular-arithmetic/Modular Inverses and Linear Congruences/"]


[extra]
pillar = "math"
track = "Modular Arithmetic"
status = "Verified"
summary = "Necessary and sufficient unit criterion ($[a] \\in (\\mathbb{Z}/n\\mathbb{Z})^\\times \\iff \\gcd(a, n) = 1$), proof that $\\mathbb{Z}/n\\mathbb{Z}$ is a field iff $n$ is prime, and complete solvability and multiplicity classification of $ax \\equiv b \\pmod{n}$."
attachments = [
  { label = "Extended Euclid & CRT Verifier", file = "/attachments/extended_euclid_crt_verifier.py", type = "SCRIPT" }
]
related = [
  "math/number-theory/modular-arithmetic/congruence-and-modular-arithmetic.md",
  "math/number-theory/unique-factorization/bezouts-identity.md",
  "math/number-theory/modular-arithmetic/chinese-remainder-theorem.md"
]
+++

## Division and linear equations modulo $n$

In [Congruence and Modular Arithmetic](@/math/number-theory/modular-arithmetic/congruence-and-modular-arithmetic.md), every class in $\mathbb{Z}/n\mathbb{Z}$ has an additive inverse, but multiplicative inverses do not always exist: modulo $6$, no class $[x]$ satisfies $[2][x] = [1]$. Here we determine exactly which classes are invertible and classify all solutions to the linear congruence $ax \equiv b \pmod n$ in terms of $\gcd(a,n)$.

## Dependency map

```mermaid
graph TD
    RING["Z/nZ ring"]
    BEZ["Bézout: gcd(a,n) = ax + ny"]
    GCDP["GCD properties: coprimality test, reduction"]
    RING --> UNIT["Unit criterion:<br/>[a] invertible iff gcd(a,n)=1"]
    BEZ --> UNIT
    UNIT --> FIELD["Z/nZ is a field iff n is prime"]
    BEZ --> LIN["Linear congruence ax = b (mod n):<br/>solvable iff gcd(a,n) | b"]
    GCDP --> LIN
    LIN --> COUNT["Exactly gcd(a,n) solutions mod n"]
    UNIT --> INV["Compute inverse by<br/>extended Euclidean algorithm"]
```

## Units and the inverse criterion

Modulo $7$, the class $[3]$ has inverse $[5]$ since $[3][5] = [15] = [1]$. Modulo $6$, the products $[2][0], \dots, [2][5]$ are $[0], [2], [4], [0], [2], [4]$, so $[1]$ never appears and $[2]$ has no inverse. The difference is that $\gcd(3,7) = 1$ while $\gcd(2,6) = 2$.

{% callout_note() %}
**Definition — Unit and inverse in Z/nZ.**

A class $[a]$ is a unit when there is a class $[x]$ with $[a][x] = [1]$; that $[x]$ is the multiplicative inverse, written $[a]^{-1}$. The set of units is $(\mathbb{Z}/n\mathbb{Z})^\times$.
{% end %}

`Type:` $[a], [x] \in \mathbb{Z}/n\mathbb{Z}$; a unit is a class, and being a unit is a property of the class, not of a chosen representative, because the operations are well-defined.

{% callout_tip() %}
**Theorem — Inverse criterion.**

$[a]$ is a unit in $\mathbb{Z}/n\mathbb{Z}$ if and only if $\gcd(a, n) = 1$.
{% end %}

**Proof.**

> $$\gcd(a,n) = 1 \iff ax + ny = 1 \text{ for some } x, y \in \mathbb{Z} \tag{1}$$
> $$ax + ny = 1 \implies ax \equiv 1 \pmod n \tag{2}$$
> $$[a][x] = [1] \implies ax - 1 = ny \implies ax - ny = 1 \tag{3}$$
>
> `Depends-on:` line $(1)$ is the coprimality test from [GCD Properties and Coprimality](@/math/number-theory/unique-factorization/gcd-properties-and-coprimality.md), itself resting on [Bézout's Identity](@/math/number-theory/unique-factorization/bezouts-identity.md).
> `Algebra:` line $(2)$ reads $ax + ny = 1$ modulo $n$: the term $ny$ is divisible by $n$, so $ax \equiv 1$, meaning $[x] = [a]^{-1}$. This proves coprime implies unit.
> `Algebra:` line $(3)$ is the converse: if $[a][x] = [1]$ then $ax \equiv 1 \pmod n$, so $ax - 1$ is a multiple of $n$, giving $ax - ny = 1$; by the coprimality test $(1)$ this forces $\gcd(a, n) = 1$. $\blacksquare$

`Convention:` the inverse is a class, and within $\\{0, \dots, n-1\\}$ it is unique, because two inverses $[x], [x']$ satisfy $[x] = [x][a][x'] = [x']$; so "the" inverse is well-defined.

### Section summary

The invertible classes in $\mathbb{Z}/n\mathbb{Z}$ are precisely those coprime to $n$, forming the unit group $(\mathbb{Z}/n\mathbb{Z})^\times$. Its size—the count of integers in $\\{1, \dots, n\\}$ coprime to $n$—is Euler's totient $\varphi(n)$, studied in [Fermat's Little Theorem, Euler's Theorem, and the Totient](@/math/number-theory/modular-arithmetic/fermats-little-theorem-eulers-theorem-and-totient.md).

## The field case and zero divisors

Modulo the prime $5$, every nonzero class is invertible: $[1]^{-1} = [1]$, $[2]^{-1} = [3]$, and $[4]^{-1} = [4]$. Modulo the composite $6$, the classes $[2]$ and $[3]$ are nonzero yet $[2][3] = [6] = [0]$; they are zero divisors, and no zero divisor can be a unit.

{% callout_tip() %}
**Theorem — Z/nZ is a field exactly when n is prime.**

$\mathbb{Z}/n\mathbb{Z}$ is a field if and only if $n$ is prime.
{% end %}

**Proof.**

> `Theorem:` if $n = p$ is prime, then every $a$ with $1 \le a \le p-1$ satisfies $\gcd(a, p) = 1$, because a prime shares no factor above $1$ with a smaller positive integer; so every nonzero class is a unit by the inverse criterion, which is the definition of a field. If $n$ is composite, write $n = ab$ with $1 < a, b < n$; then $[a] \neq [0]$ and $[b] \neq [0]$ but $[a][b] = [n] = [0]$, so $[a]$ is a zero divisor and has no inverse, and $\mathbb{Z}/n\mathbb{Z}$ is not a field. $\blacksquare$

`Cross-domain:` the prime-modulus fields $\mathbb{Z}/p\mathbb{Z}$ (written $\mathbb{F}_p$) are the base finite fields used in coding theory and elliptic-curve cryptography.

## The linear congruence $ax \equiv b \pmod n$

When $[a]$ is invertible, solving is direct: for $3x \equiv 4 \pmod 7$, multiplying by $[3]^{-1} = [5]$ gives the unique solution $x \equiv 5 \cdot 4 = 20 \equiv 6 \pmod 7$ (check: $3 \cdot 6 = 18 \equiv 4$).

When $[a]$ is not invertible, solutions may fail to exist: for $2x \equiv 3 \pmod 4$, $2x$ is always even ($0$ or $2 \pmod 4$), never $3$, because $\gcd(2,4) = 2 \nmid 3$.

{% callout_tip() %}
**Theorem — Solvability and count.**

The congruence $ax \equiv b \pmod n$ has a solution if and only if $g \mid b$, where $g = \gcd(a, n)$. When it is solvable, the solutions form exactly $g$ distinct classes modulo $n$.
{% end %}

Proof outline: rewrite $ax \equiv b \pmod n$ as the linear Diophantine equation $ax - ny = b$ and apply Bézout's combination set. To count solutions when $g \mid b$, divide the congruence and modulus by $g$ to obtain a unique solution modulo $n/g$, which lifts to $g$ distinct classes modulo $n$.

**Proof.**

> Solvability:
> $$ax \equiv b \pmod n \iff ax - b = ny \iff ax - ny = b \tag{4}$$
>
> `Algebra:` line $(4)$ turns the congruence into a two-variable linear equation in $x, y$.
> `Depends-on:` by the combination set in [Bézout's Identity](@/math/number-theory/unique-factorization/bezouts-identity.md), the values of $ax - ny$ are exactly the multiples of $g = \gcd(a, n)$, so $ax - ny = b$ has an integer solution if and only if $g \mid b$.
>
> Count, assuming $g \mid b$:
> $$\frac{a}{g}\\,x \equiv \frac{b}{g} \pmod{\frac{n}{g}}, \qquad \gcd\\!\left(\tfrac{a}{g}, \tfrac{n}{g}\right) = 1 \tag{5}$$
> $$x \equiv x_0 \pmod{\tfrac{n}{g}} \tag{6}$$
> $$x_0,\ x_0 + \tfrac{n}{g},\ x_0 + 2\tfrac{n}{g},\ \dots,\ x_0 + (g-1)\tfrac{n}{g} \tag{7}$$
>
> `Algebra:` line $(5)$ divides the congruence and the modulus by $g$; the new coefficient and modulus are coprime by the reduction fact in [GCD Properties and Coprimality](@/math/number-theory/unique-factorization/gcd-properties-and-coprimality.md).
> `Theorem:` line $(6)$ solves $(5)$: a coprime coefficient is a unit modulo $n/g$, so there is exactly one solution class $x_0$ modulo $n/g$.
> `Theorem:` line $(7)$ counts: the single class modulo $n/g$ splits into $g$ classes modulo $n$, namely $x_0 + k(n/g)$ for $k = 0, 1, \dots, g-1$, and these are distinct modulo $n$ and exhaust the solutions. So there are exactly $g$ solution classes. $\blacksquare$

## Computing the inverse and the solution

By hand, when $\gcd(a,n) = 1$, run the extended Euclidean algorithm on $a$ and $n$ to find $ax + ny = 1$; then $[a]^{-1} = [x]$ and the solution to $ax \equiv b \pmod n$ is $x \equiv a^{-1} b$. For example, $3 \cdot 5 + 7 \cdot (-2) = 1$ gives $[3]^{-1} = [5] \pmod 7$.

```python
def ext_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Return (g, x, y) with g = gcd(a, b) = a*x + b*y.

    Standard extended Euclidean algorithm, tracking the Bézout coefficients
    alongside the remainders (see the Euclidean-algorithm note).
    """
    old_r, r = a, b
    old_x, x = 1, 0
    old_y, y = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_x, x = x, old_x - q * x
        old_y, y = y, old_y - q * y
    return old_r, old_x, old_y


def mod_inverse(a: int, n: int) -> int:
    """Return the inverse of a modulo n, or raise if a is not coprime to n.

    Solves a*x + n*y = 1 by ext_gcd; the inverse is x reduced into
    {0, ..., n-1}. Raises ValueError when gcd(a, n) != 1, matching the
    inverse criterion.
    """
    g, x, _ = ext_gcd(a % n, n)
    if g != 1:
        raise ValueError(f"{a} has no inverse mod {n}: gcd = {g}")
    return x % n


def solve_linear_congruence(a: int, b: int, n: int) -> list[int]:
    """Return all solution classes of a*x = b (mod n) in {0, ..., n-1}.

    Returns [] when unsolvable (g does not divide b); otherwise returns
    exactly g = gcd(a, n) solutions, per the count theorem.
    """
    g, x, _ = ext_gcd(a % n, n)
    if b % g != 0:
        return []
    x0 = (x * (b // g)) % (n // g)          # unique solution mod n/g
    return [(x0 + k * (n // g)) % n for k in range(g)]
```

`Conditioning:` the extended Euclidean algorithm runs in about the number of digits of $n$, so inversion is cheap even for the large moduli used in cryptography; this speed is why $\mathbb{Z}/n\mathbb{Z}$ is practical for computation.
`Representable:` all quantities are exact integers reduced into $\\{0, \dots, n-1\\}$, so there is no round-off; failure appears only as the raised error when $\gcd(a,n) \neq 1$, which is a genuine absence of an inverse, not a numerical artifact.

## Examples

**Easy.** Invert $[3]$ modulo $7$. By hand, seek $3x \equiv 1$; testing, $3 \cdot 5 = 15 \equiv 1$, so $[3]^{-1} = [5]$.
```python
mod_inverse(3, 7)   # -> 5
```

**Moderate.** Solve $3x \equiv 4 \pmod 7$. By hand, $x \equiv 3^{-1}\cdot 4 = 5 \cdot 4 = 20 \equiv 6$.
```python
solve_linear_congruence(3, 4, 7)   # -> [6]
```

**Hard.** Solve $231x \equiv 228 \pmod{345}$. By hand, $\gcd(231, 345) = 3$ and $3 \mid 228$, so there are exactly $3$ solution classes. Dividing by $3$ gives $77x \equiv 76 \pmod{115}$ with $\gcd(77,115)=1$; the inverse of $77$ modulo $115$ is $3$ (since $77 \cdot 3 = 231 = 2\cdot 115 + 1$), so $x \equiv 3 \cdot 76 = 228 \equiv 113 \pmod{115}$. The three solutions modulo $345$ are $113, 228, 343$.
```python
solve_linear_congruence(231, 228, 345)   # -> [113, 228, 343]
```

**Edge case, coefficient coprime to modulus.** When $\gcd(a,n) = 1$, the count is $g = 1$, so there is exactly one solution class for every $b$. By hand, $5x \equiv 2 \pmod 9$: $\gcd(5,9)=1$, $5^{-1} = 2$ (since $5\cdot 2 = 10 \equiv 1$), so $x \equiv 2\cdot 2 = 4$, the unique solution.
```python
solve_linear_congruence(5, 2, 9)   # -> [4]
```

**Counterexample A, no inverse.** $[2]$ modulo $6$ has no inverse, because $\gcd(2,6) = 2 \neq 1$. Failure mode: the inverse criterion fails, so `mod_inverse` raises.
```python
mod_inverse(2, 6)   # -> ValueError: gcd = 2
```

**Counterexample B, unsolvable congruence.** $2x \equiv 3 \pmod 4$ has no solution, because $\gcd(2,4) = 2$ does not divide $3$. Failure mode: the solvability condition $g \mid b$ fails, a different failure from A, which was about invertibility of a single class.
```python
solve_linear_congruence(2, 3, 4)   # -> []
```

**Disguised use, modular division.** Dividing by $[a]$ modulo $n$ means multiplying by $[a]^{-1}$: $[4] / [3] \pmod 7$ is $[4][3]^{-1} = [4][5] = [20] = [6]$.
```python
(4 * mod_inverse(3, 7)) % 7   # -> 6
```

**Application, affine cipher decryption.** An affine cipher encrypts a letter $x$ as $y \equiv ax + b \pmod{26}$. Decryption solves for $x$: $x \equiv a^{-1}(y - b) \pmod{26}$, which requires $\gcd(a, 26) = 1$ so that $a^{-1}$ exists; this is why affine-cipher keys must use a multiplier coprime to $26$. Domain: classical cryptography. By hand, with $a = 5$, $b = 8$, ciphertext $y = 15$: $a^{-1} = 21$ modulo $26$ (since $5 \cdot 21 = 105 = 4\cdot 26 + 1$), so $x \equiv 21(15 - 8) = 21 \cdot 7 = 147 \equiv 17$.
```python
(mod_inverse(5, 26) * (15 - 8)) % 26   # -> 17
```

## Summary

`For:` determines which residue classes are invertible and solves $ax \equiv b \pmod n$.

`Assumes:` [Bézout's Identity](@/math/number-theory/unique-factorization/bezouts-identity.md) (lines $(2)$–$(4)$) and coprime reduction from [GCD Properties and Coprimality](@/math/number-theory/unique-factorization/gcd-properties-and-coprimality.md) (line $(5)$).

`Produces:` the unit criterion $\gcd(a,n) = 1$, the field criterion ($n$ prime), the solvability and solution-count theorem for $ax \equiv b \pmod n$, and the extended-Euclidean algorithm for modular inverses.

`Pattern-match:` compute $\gcd(a,n)$ first whenever dividing modulo $n$ or solving $ax \equiv b \pmod n$—it determines invertibility, solvability, and the number of solutions. See [Fermat's Little Theorem, Euler's Theorem, and the Totient](@/math/number-theory/modular-arithmetic/fermats-little-theorem-eulers-theorem-and-totient.md) for $|(\mathbb{Z}/n\mathbb{Z})^\times| = \varphi(n)$.
