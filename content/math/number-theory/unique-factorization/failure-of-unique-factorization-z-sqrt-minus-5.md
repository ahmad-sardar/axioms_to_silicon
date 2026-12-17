+++
title = "Failure of Unique Factorization in Z[sqrt(-5)]"
date = 2026-07-15
weight = 10
aliases = ["/axiomstosilicon/mathematics/number-theory/unique-factorization/Failure of Unique Factorization in Z(sqrt-5)/"]


[extra]
pillar = "math"
track = "Unique Factorization"
status = "Verified"
summary = "Explicit counterexample in $\\mathbb{Z}[\\sqrt{-5}]$ where $6 = 2 \\cdot 3 = (1 + \\sqrt{-5})(1 - \\sqrt{-5})$ admits two distinct irreducible factorizations, proved via multiplicative norm $N(a + b\\sqrt{-5}) = a^2 + 5b^2$."
related = [
  "math/number-theory/unique-factorization/fundamental-theorem-of-arithmetic.md",
  "math/number-theory/unique-factorization/euclids-lemma-and-unique-factorization.md"
]
+++

## Why unique factorization is specific to $\mathbb{Z}$

[Fundamental Theorem of Arithmetic](@/math/number-theory/unique-factorization/fundamental-theorem-of-arithmetic.md) proves unique factorization in $\mathbb{Z}$. To verify that uniqueness does not hold automatically in every integral domain, we construct the quadratic ring $\mathbb{Z}[\sqrt{-5}]$, use its norm to exhibit two inequivalent irreducible factorizations of $6$, and identify which property of $\mathbb{Z}$ fails.

## Dependency map

```mermaid
graph TD
    RING["Ring Z[sqrt(-5)]:<br/>a + b*sqrt(-5), a,b in Z"]
    RING --> NORM["Norm N = a^2 + 5b^2:<br/>multiplicative"]
    NORM --> UNITS["Units = norm 1 = {+1,-1}"]
    NORM --> IRR["2, 3, 1±sqrt(-5) irreducible<br/>(norms 2, 3 unreachable)"]
    UNITS --> DIFF["Two factorizations of 6<br/>genuinely different"]
    IRR --> DIFF
    DIFF --> FAIL["Unique factorization fails"]
    NORM --> NOTPRIME["2 irreducible but not prime:<br/>Euclid's lemma fails"]
    NOTPRIME --> DIAG["No division algorithm,<br/>so no Bezout, so no Euclid's lemma"]
```

## General ring vocabulary

{% callout_note() %}
**Definition — Integral domain, unit, divides.**

An integral domain is a commutative ring with $1 \neq 0$ and no zero divisors ($\alpha\beta = 0$ forces $\alpha = 0$ or $\beta = 0$). $\alpha \mid \beta$ means $\beta = \alpha\gamma$ for a ring element $\gamma$. A unit has a multiplicative inverse in the ring.
{% end %}

`Depends-on:` this generalizes [Divisibility](@/math/number-theory/unique-factorization/divisibility.md) from $\mathbb{Z}$ to an arbitrary ring. In a domain, cancellation holds: $\alpha\gamma = \beta\gamma$ with $\gamma \neq 0$ gives $\alpha = \beta$.
`Type:` in $\mathbb{Z}$ our definition of a prime number (only divisors $1$ and itself) was an irreducibility condition, and [Euclid's Lemma and Unique Factorization Revisited](@/math/number-theory/unique-factorization/euclids-lemma-and-unique-factorization.md) upgraded it to the prime property. This note is about a ring where those two conditions come apart.

## The ring $\mathbb{Z}[\sqrt{-5}]$

Here $\sqrt{-5}$ is the complex number satisfying $(\sqrt{-5})^2 = -5$. Examples of elements include $3$, $1 + \sqrt{-5}$, and $2 - 3\sqrt{-5}$; for instance, $(1+\sqrt{-5})(1-\sqrt{-5}) = 1 - (-5) = 6$.

{% callout_note() %}
**Definition — The ring.**

$$\mathbb{Z}[\sqrt{-5}] = \\{\\, a + b\sqrt{-5} : a, b \in \mathbb{Z} \\,\\}. \tag{1}$$
{% end %}

$$(a + b\sqrt{-5})(c + d\sqrt{-5}) = (ac - 5bd) + (ad + bc)\sqrt{-5} \tag{2}$$

`Algebra:` line $(2)$ uses $(\sqrt{-5})^2 = -5$; the outputs are integers, so the set is closed under multiplication and is a commutative ring.
`Type:` it is a subset of $\mathbb{C}$, which has no zero divisors, so $\mathbb{Z}[\sqrt{-5}]$ is an integral domain and cancellation is available.

## The norm

The norm maps divisibility questions in $\mathbb{Z}[\sqrt{-5}]$ to divisibility in $\mathbb{Z}$. For example, $N(3) = 9$, $N(1 + \sqrt{-5}) = 1 + 5 = 6$, and $N(2 - 3\sqrt{-5}) = 4 + 45 = 49$.

{% callout_note() %}
**Definition — Norm.**

$$N(a + b\sqrt{-5}) = a^2 + 5b^2 = \alpha\bar\alpha = |\alpha|^2, \tag{3}$$
where $\bar\alpha = a - b\sqrt{-5}$ is the complex conjugate.
{% end %}

{% callout_tip() %}
**Property — Norm properties.**

(1) $N(\alpha)$ is a nonnegative integer, zero only when $\alpha = 0$.
(2) Multiplicative: $N(\alpha\beta) = N(\alpha)N(\beta)$.
(3) If $\alpha \mid \beta$ then $N(\alpha) \mid N(\beta)$ in $\mathbb{Z}$.
{% end %}

**Proof.**

> `Algebra:` (2) from $N(\alpha) = \alpha\bar\alpha$ and $\overline{\alpha\beta} = \bar\alpha\bar\beta$: $N(\alpha\beta) = \alpha\beta\bar\alpha\bar\beta = N(\alpha)N(\beta)$. Direct check: $(ac-5bd)^2 + 5(ad+bc)^2 = (a^2+5b^2)(c^2+5d^2)$.
> `Depends-on:` (3) from $\beta = \alpha\gamma$ gives $N(\beta) = N(\alpha)N(\gamma)$, and $N(\gamma) \in \mathbb{Z}$. This turns ring divisibility into integer divisibility.

## The units are exactly ±1

{% callout_tip() %}
**Theorem — Units.**

$$\alpha \text{ is a unit} \iff N(\alpha) = 1, \qquad \text{and the only units are } \pm 1. \tag{4}$$
{% end %}

**Proof.**

> `Depends-on:` if $\alpha\beta = 1$ then $N(\alpha)N(\beta) = 1$ with positive integer norms, so $N(\alpha) = 1$. Conversely $N(\alpha) = 1$ means $\alpha\bar\alpha = 1$ with $\bar\alpha$ in the ring, so $\alpha$ is a unit.
>
> `Algebra:` $a^2 + 5b^2 = 1$ forces $b = 0$ (else $\ge 5$) and $a = \pm 1$, so the units are $\pm 1$.

`Type:` "the same factorization" is judged up to units, so here only up to a factor of $\pm 1$, exactly as in $\mathbb{Z}$.

## Irreducible versus prime

{% callout_note() %}
**Definition — Irreducible and prime elements.**

A nonzero non-unit $\pi$ is irreducible if $\pi = \alpha\beta$ forces $\alpha$ or $\beta$ to be a unit. It is prime if $\pi \mid \alpha\beta$ forces $\pi \mid \alpha$ or $\pi \mid \beta$.
{% end %}

{% callout_tip() %}
**Theorem — Prime implies irreducible.**

In an integral domain, every prime element is irreducible.
{% end %}

**Proof.**

> `Theorem:` if $\pi$ is prime and $\pi = \alpha\beta$, then $\pi \mid \alpha\beta$, so $\pi \mid \alpha$ (say), $\alpha = \pi\gamma$, giving $\pi = \pi\gamma\beta$; cancel $\pi$ to get $1 = \gamma\beta$, so $\beta$ is a unit. $\blacksquare$

`Type:` the reverse, irreducible implies prime, holds in $\mathbb{Z}$ (that was Euclid's lemma) and in every unique factorization domain, but not in general. This ring is where it fails.

## The two factorizations of 6, and irreducibility

$$6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5}) \tag{5}$$
$$N(2) = 4, \quad N(3) = 9, \quad N(1 \pm \sqrt{-5}) = 6 \tag{6}$$

Note that $a^2 + 5b^2 = 2$ and $a^2 + 5b^2 = 3$ have no integer solutions: $b = 0$ requires $a^2 \in \\{2,3\\}$, and $|b| \ge 1$ gives $a^2 + 5b^2 \ge 5$. Hence no element of $\mathbb{Z}[\sqrt{-5}]$ has norm $2$ or $3$.

{% callout_tip() %}
**Theorem — The four factors are irreducible.**

$2$, $3$, $1 + \sqrt{-5}$, and $1 - \sqrt{-5}$ are each irreducible in $\mathbb{Z}[\sqrt{-5}]$.
{% end %}

**Proof.**

> `Depends-on:` if $2 = \alpha\beta$ with non-units, $N(\alpha)N(\beta) = 4$ with each $> 1$, so both are $2$; no element has norm $2$, contradiction. For $3$, both would be $3$; impossible. For $1 \pm \sqrt{-5}$, $N(\alpha)N(\beta) = 6$ with each $> 1$ forces $\\{N(\alpha),N(\beta)\\} = \\{2,3\\}$; both impossible. $\blacksquare$

## The two factorizations are genuinely different

{% callout_tip() %}
**Theorem — Inequivalent factorizations.**

The lists $\\{2, 3\\}$ and $\\{1+\sqrt{-5}, 1-\sqrt{-5}\\}$ are not the same up to order and units.
{% end %}

**Proof.**

> `Depends-on:` two elements are associates when one is a unit times the other; by $(4)$ the units are $\pm 1$, so associates have equal norm. From $(6)$, $N(2) = 4$ and $N(3) = 9$, while $N(1 \pm \sqrt{-5}) = 6$; since $4 \neq 6$ and $9 \neq 6$, neither $2$ nor $3$ is an associate of $1 \pm \sqrt{-5}$. So the two factorizations of $6$ are genuinely different, and unique factorization fails. $\blacksquare$

## Irreducible but not prime

{% callout_tip() %}
**Theorem — 2 is irreducible but not prime.**

$$2 \mid 6 = (1+\sqrt{-5})(1-\sqrt{-5}), \qquad 2 \nmid (1+\sqrt{-5}), \qquad 2 \nmid (1-\sqrt{-5}). \tag{7}$$
{% end %}

**Proof.**

> `Depends-on:` if $2 \mid (1+\sqrt{-5})$, then by norm divisibility $N(2) = 4$ divides $N(1+\sqrt{-5}) = 6$; but $4 \nmid 6$. Same for $1 - \sqrt{-5}$. So $2$ divides the product but neither factor: Euclid's lemma fails. $\blacksquare$

`Cross-domain:` in $\mathbb{Z}$, Euclid's lemma followed from [The Division Algorithm](@/math/number-theory/unique-factorization/division-algorithm.md) $\to$ [The Euclidean Algorithm and the GCD](@/math/number-theory/unique-factorization/euclidean-algorithm-and-gcd.md) $\to$ [Bézout's Identity](@/math/number-theory/unique-factorization/bezouts-identity.md) $\to$ [Euclid's Lemma and Unique Factorization Revisited](@/math/number-theory/unique-factorization/euclids-lemma-and-unique-factorization.md). Every link depended on having a division algorithm with strictly decreasing remainders. Because $\mathbb{Z}[\sqrt{-5}]$ is not a Euclidean domain (nor a PID), Bézout's identity and Euclid's lemma fail, so irreducible elements need not be prime and unique factorization breaks down.

## Summary

`For:` demonstrates that unique factorization is not automatic in integral domains by exhibiting two inequivalent irreducible factorizations of $6$ in $\mathbb{Z}[\sqrt{-5}]$.

`Assumes:` multiplicativity of $N(a+b\sqrt{-5}) = a^2 + 5b^2$ and the absence of elements of norm $2$ or $3$.

`Produces:` the norm properties, unit classification ($\pm 1$), irreducibility of $2, 3, 1 \pm \sqrt{-5}$, inequivalence of the two factorizations of $6$, and the counterexample showing $2$ is irreducible but not prime.

`Pattern-match:` before assuming unique factorization in a ring, verify that it is a UFD; in quadratic integer rings, the norm tests irreducibility and associates. Recovering unique factorization via ideals in Dedekind domains is the starting point of algebraic number theory.
