+++
title = "Bézout's Identity"
date = 2026-07-11
weight = 6
aliases = [
  "/axiomstosilicon/mathematics/number-theory/unique-factorization/Bézout's Identity/"
]


[extra]
pillar = "math"
track = "Unique Factorization"
status = "Verified"
summary = "Constructive back-substitution proof that $\\gcd(a, b) = ax + by$ for integers $x, y$, characterizing the ideal $a\\mathbb{Z} + b\\mathbb{Z}$ as exact multiples of $\\gcd(a, b)$."
attachments = [
  { label = "Extended Euclid & CRT Verifier", file = "/attachments/extended_euclid_crt_verifier.py", type = "SCRIPT" }
]
related = [
  "math/number-theory/unique-factorization/euclidean-algorithm-and-gcd.md",
  "math/number-theory/unique-factorization/euclids-lemma-and-unique-factorization.md"
]
+++

## Writing the gcd as a linear combination

[The Euclidean Algorithm and the GCD](@/math/number-theory/unique-factorization/euclidean-algorithm-and-gcd.md) computes $\gcd(a,b)$ without expressing it in terms of $a$ and $b$. Here we prove $\gcd(a,b) = ax + by$ for integers $x, y$ (called Bézout coefficients), which underlies both [Euclid's Lemma and Unique Factorization Revisited](@/math/number-theory/unique-factorization/euclids-lemma-and-unique-factorization.md) and linear Diophantine equations $ax + by = c$.

## Dependency map

```mermaid
graph TD
    ALG["Euclidean algorithm:<br/>the remainder equations"]
    ALG --> REARR["Rearrange each line:<br/>remainder = dividend - divisor * quotient"]
    REARR --> BEZ["Bézout: gcd(a,b) = ax + by<br/>by back-substitution"]
    BEZ --> SET["Values of ax + by<br/>= exact multiples of gcd(a,b)"]
    SET --> EL["Euclid's Lemma and Unique Factorization Revisited"]
```

Bézout's identity follows from reading the Euclidean algorithm equations backward, and it characterizes the set of integer linear combinations $ax + by$.

## Rearranging the remainder equations

Each division line of the algorithm can be solved for its remainder:
$$\text{remainder} = \text{dividend} - \text{divisor} \cdot \text{quotient}. \tag{$\ast$}$$

`Why-this-form:` each remainder is written as an integer linear combination of the two preceding terms, so repeated substitution eliminates intermediate remainders until only $a$ and $b$ remain.

## Worked example of back-substitution

For $\gcd(252, 105) = 21$, the Euclidean algorithm produces $252 = 2 \cdot 105 + 42$, $105 = 2 \cdot 42 + 21$, and $42 = 2 \cdot 21 + 0$. Solving for $21$ and substituting $42$:
$$21 = 105 - 2 \cdot 42, \qquad 42 = 252 - 2 \cdot 105,$$
$$21 = 105 - 2(252 - 2 \cdot 105) = (-2)\cdot 252 + 5 \cdot 105.$$
Verifying: $(-2)(252) + 5(105) = -504 + 525 = 21$, giving $x = -2$ and $y = 5$.

`Type:` Bézout coefficients $x, y \in \mathbb{Z}$ can be negative.

## The statement

{% callout_tip() %}
**Theorem — Bézout's identity.**

For integers $a, b$ not both zero, there exist integers $x, y$ with
$$\gcd(a,b) = ax + by. \tag{1}$$
{% end %}

Proof outline: prove by induction on the remainder sequence that every remainder is an integer linear combination of $a$ and $b$. Since the last nonzero remainder is $\gcd(a,b)$, the identity follows.

**Proof.**

> Set $r_{-1} := a$ and $r_0 := b$ for uniform indexing. The algorithm's rearranged line is
> $$r_i = r_{i-2} - q_i\\, r_{i-1}. \tag{2}$$
>
> Base cases:
> $$a = a \cdot 1 + b \cdot 0, \qquad b = a \cdot 0 + b \cdot 1. \tag{3}$$
>
> Inductive step, assuming the two previous remainders are combinations of $a$ and $b$:
> $$r_{i-2} = a x_{i-2} + b y_{i-2}, \qquad r_{i-1} = a x_{i-1} + b y_{i-1} \tag{4}$$
> $$r_i = (a x_{i-2} + b y_{i-2}) - q_i (a x_{i-1} + b y_{i-1}) \tag{5}$$
> $$r_i = a\\,(x_{i-2} - q_i x_{i-1}) + b\\,(y_{i-2} - q_i y_{i-1}) \tag{6}$$
>
> `Algebra:` line $(2)$ is the rearrangement $(\ast)$, the only algebraic move.
>
> `Definition:` line $(3)$ anchors the induction: $a$ and $b$ are combinations of $a$ and $b$.
>
> `Assumption:` line $(4)$ is the inductive hypothesis on the two remainders one and two lines up.
>
> `Algebra:` line $(5)$ substitutes $(4)$ into $(2)$.
>
> `Algebra:` line $(6)$ regroups; the new coefficients are integers because they are built from integers by multiplication and subtraction (closure of $\mathbb{Z}$).
>
> By induction every remainder is a combination of $a$ and $b$. The last nonzero remainder is $\gcd(a,b)$ by [The Euclidean Algorithm and the GCD](@/math/number-theory/unique-factorization/euclidean-algorithm-and-gcd.md), so $\gcd(a,b) = ax + by$. $\blacksquare$

## The set of combinations equals the multiples of the gcd

{% callout_tip() %}
**Theorem — Combination set.**

The set $\\{ ax + by : x, y \in \mathbb{Z} \\}$ is exactly the set of multiples of $\gcd(a,b)$.
{% end %}

**Proof.**

> `Property:` any common divisor of $a$ and $b$ divides every $ax + by$ by linearity, so $\gcd(a,b)$ divides every value; every combination is a multiple of the gcd.
>
> `Depends-on:` Bézout $(1)$ supplies the reverse: $\gcd(a,b)$ is itself a value, at the coefficients $x, y$ from $(1)$; scaling gives every multiple $m \cdot \gcd(a,b) = a(mx) + b(my)$. So the two sets coincide, and the smallest positive value of $ax + by$ is the gcd. $\blacksquare$

`Cross-domain:` this shows that $\\{ax + by : x, y \in \mathbb{Z}\\}$ is generated by a single element $\gcd(a,b)$—a principal ideal, the defining property of principal ideal domains in ring theory.

## Summary

`For:` expresses $\gcd(a,b)$ as an integer linear combination $ax + by$, enabling modular inverses and the standard proof of [Euclid's Lemma and Unique Factorization Revisited](@/math/number-theory/unique-factorization/euclids-lemma-and-unique-factorization.md).

`Assumes:` the remainder equations from [The Euclidean Algorithm and the GCD](@/math/number-theory/unique-factorization/euclidean-algorithm-and-gcd.md) and closure of $\mathbb{Z}$ under multiplication and subtraction.

`Produces:` Bézout's identity $(1)$ and the characterization of $\\{ax + by : x, y \in \mathbb{Z}\\}$ as the multiples of $\gcd(a,b)$.

`Pattern-match:` use Bézout's identity to solve linear Diophantine equations $ax + by = c$ (solvable iff $\gcd(a,b) \mid c$), compute modular inverses when $\gcd(a,m) = 1$, or convert coprimality into an algebraic equation.
