+++
title = "Divisibility"
date = 2026-07-06
weight = 1
aliases = ["/axiomstosilicon/mathematics/number-theory/unique-factorization/Divisibility/"]


[extra]
pillar = "math"
track = "Unique Factorization"
status = "Verified"
summary = "Formal definition of the divisibility relation $a \\mid b$ in $\\mathbb{Z}$, establishing reflexivity, transitivity, positive antisymmetry, the divisor size bound $|a| \\le |b|$, and linear-combination closure."
related = [
  "math/number-theory/construction-of-integers.md",
  "math/number-theory/unique-factorization/division-algorithm.md"
]
+++

## The divisibility relation

Primes, the greatest common divisor, factorization, and the Euclidean algorithm are all defined in terms of the relation "$a$ divides $b$." This note defines the relation and proves the basic properties used throughout the rest of the unit.

## Dependency map

```mermaid
graph TD
    Z["Integers Z:<br/>closed under +, -, *"]
    Z --> DEF["The divides relation:<br/>a | b iff b = ak"]
    DEF --> BASIC["Basic properties:<br/>reflexive, transitive,<br/>antisymmetric on positives"]
    DEF --> SIZE["Divisor size bound:<br/>a | b, b != 0 implies |a| <= |b|"]
    DEF --> LIN["Linearity:<br/>d | x, d | y implies d | (mx + ny)"]
    BASIC --> ORD["Divides is a partial order<br/>on the positive integers"]
    LIN --> USE["Feeds: FTA, Euclidean algorithm,<br/>gcd properties"]
```

## The divides relation

For example, $3 \mid 12$ because $12 = 3 \cdot 4$ (with multiplier $k = 4$), whereas $5 \nmid 12$ because no integer $k$ satisfies $12 = 5k$.

{% callout_note() %}
**Definition — Divides.**

For integers $a, b$, the statement $a \mid b$ ("$a$ divides $b$") means there exists an integer $k$ with $b = ak$. The integer $a$ is then a divisor or factor of $b$, and $b$ is a multiple of $a$.
{% end %}

`Type:` $a, b, k \in \mathbb{Z}$.
`Why-this-form:` the definition uses only multiplication of integers, with no reference to fractions. "Divides evenly" is exactly the existence of a whole-number multiplier $k$.

{% callout_warning() %}
**Distinction — The relation versus the quotient.**

$a \mid b$ is a relation that is either true or false. It is not the number $b / a$. The statement $2 \mid 6$ is true; it is not equal to the number $3$.
{% end %}

{% callout_tip() %}
**Property — Edge cases with 0 and 1.**

Every integer divides $0$, because $0 = a \cdot 0$. The integer $1$ divides every integer, because $b = 1 \cdot b$. The integer $0$ divides only $0$, because $0 = 0 \cdot k$ forces the multiple to be $0$.
{% end %}

`Convention:` these three cases are stated separately on concrete values so no general rule silently mishandles them.

## Basic properties
  

{% callout_tip() %}
**Property — Reflexive, transitive, antisymmetric.**

For integers $a, b, c$:
(i) $a \mid a$;
(ii) if $a \mid b$ and $b \mid c$ then $a \mid c$;
(iii) if $a \mid b$ and $b \mid a$ with $a, b > 0$, then $a = b$.
{% end %}

**Proof.**

> `Definition:` (i) holds since $a = a \cdot 1$.
> `Algebra:` (ii) from $b = ak$ and $c = b\ell$ gives $c = a(k\ell)$ with $k\ell \in \mathbb{Z}$, so $a \mid c$ (for instance, $2 \mid 6$ and $6 \mid 30$ implies $2 \mid 30$).
> `Theorem:` (iii) from $b = ak$ and $a = b\ell$ gives $a = a k \ell$, so $k\ell = 1$ by cancellation; with $a, b > 0$ the multipliers are positive, so $k = \ell = 1$ and $a = b$.

## The divisor size bound

For example, $4 \mid 12$ and $|4| \le |12|$. A positive divisor cannot exceed the nonzero integer it divides.

{% callout_tip() %}
**Theorem — Divisor size bound.**

If $a \mid b$ and $b \neq 0$, then $|a| \le |b|$.
{% end %}

**Proof.**

> `Algebra:` $b = ak$ with $b \neq 0$ forces $k \neq 0$, so $|k| \ge 1$; then $|b| = |a|\\,|k| \ge |a|$.

`Type:` this bound guarantees that a nonzero integer has only finitely many positive divisors, so a largest common divisor $\gcd(a,b)$ always exists.

## Linearity

For example, $3 \mid 12$ and $3 \mid 6$, so $3 \mid (12 - 6) = 6$ and $3 \mid (12 + 6) = 18$. Any common divisor of two integers divides their sum and difference.

{% callout_tip() %}
**Property — Linearity of divisibility.**

If $d \mid x$ and $d \mid y$, then $d \mid (mx + ny)$ for all integers $m, n$.
{% end %}

**Proof.**

> `Algebra:` from $x = ds$ and $y = dt$, $mx + ny = d(ms + nt)$ with $ms + nt \in \mathbb{Z}$, so $d \mid (mx + ny)$.

`Type:` the special cases $m = n = 1$ (sum) and $m = 1, n = -1$ (difference) are used in the remainder-swap lemma of [The Euclidean Algorithm and the GCD](@/math/number-theory/unique-factorization/euclidean-algorithm-and-gcd.md) and in the uniqueness proof of [Fundamental Theorem of Arithmetic](@/math/number-theory/unique-factorization/fundamental-theorem-of-arithmetic.md).

## Divisibility as a partial order

`POV:` on the positive integers, the divides relation is reflexive, antisymmetric, and transitive, so it forms a partial order. The integer $1$ is the bottom element (it divides every integer), and the primes sit immediately above $1$ since their only positive divisors are $1$ and themselves.

## Summary

`For:` fixes the definition of divisibility and the core properties used in later proofs.

`Assumes:` closure of $\mathbb{Z}$ under addition, subtraction, and multiplication. Well-ordering is not needed here; it enters in [The Division Algorithm](@/math/number-theory/unique-factorization/division-algorithm.md).

`Produces:` the definition $a \mid b \iff b = ak$; edge cases for $0$ and $1$; reflexivity, transitivity, and antisymmetry; the divisor size bound; and linearity.

`Pattern-match:` use linearity whenever two terms share a common divisor and are combined by addition or subtraction, and use the size bound when proving that a largest divisor exists.
