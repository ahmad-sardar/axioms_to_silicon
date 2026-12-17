+++
title = "Construction of the Rational Numbers"
date = 2026-07-06
weight = 4
aliases = ["/axiomstosilicon/mathematics/number-theory/construction-of-rational-numbers/"]


[extra]
pillar = "math"
track = "Number Theory"
status = "Verified"
summary = "Field-of-fractions construction of $\\mathbb{Q}$ from $\\mathbb{Z}$ via cross-multiplication equivalence classes $(a, b) \\sim (c, d) \\iff ad = bc$, establishing multiplicative inverses and ordered-field embedding."
related = [
  "math/number-theory/construction-of-integers.md",
  "math/analysis/real-number-system.md"
]
+++

## Extending $\mathbb{Z}$ so every nonzero element is invertible

The integers $\mathbb{Z}$ are closed under addition, subtraction, and multiplication, but not division: $2x = 1$ has no solution in $\mathbb{Z}$. Enlarging $\mathbb{Z}$ into the smallest field in which every nonzero element has a multiplicative inverse yields the rational numbers $\mathbb{Q}$.

Because multiple fractions represent the same quantity—such as $(1,2)$, $(2,4)$, and $(3,6)$—we define a rational number as an equivalence class of numerator–denominator pairs $(a, b)$ ($b \neq 0$) under cross-multiplication. This mirrors the construction of $\mathbb{Z}$ from $\mathbb{N} \times \mathbb{N}$ by additive equivalence.

## Dependency map

```mermaid
graph TD
    Z["Integers Z:<br/>integral domain, cancellation holds"]
    EQ["Equivalence relation:<br/>partitions a set into classes"]
    Z --> REL["Cross-multiplication relation:<br/>(a,b) ~ (c,d) iff ad = bc"]
    EQ --> REL
    REL --> Q["Q = set of classes [a,b], b =/= 0"]
    Q --> OPS["Well-defined + and *"]
    OPS --> FIELD["Q is a field:<br/>every nonzero element invertible"]
    FIELD --> ORD["Order and the embedding of Z"]
```

## Prerequisites

Recall that $\mathbb{Z}$ is an integral domain: a commutative ring with no zero divisors ($mn = 0 \implies m = 0 \text{ or } n = 0$), which gives cancellation ($mk = nk$ with $k \neq 0 \implies m = n$). An equivalence relation (reflexive, symmetric, transitive) partitions a set into disjoint equivalence classes. A field is a commutative ring with $1 \neq 0$ in which every nonzero element has a multiplicative inverse.

## The cross-multiplication relation

Represent a fraction as an ordered pair of integers $(a, b)$ with $b \neq 0$. The pairs
$$(1, 2), \quad (2, 4), \quad (3, 6), \quad (-5, -10)$$
all represent one half: they share equal cross-products ($1 \cdot 4 = 2 \cdot 2$, $2 \cdot 6 = 4 \cdot 3$, $1 \cdot 6 = 2 \cdot 3$).

{% callout_note() %}
**Definition — The set of pairs and the relation.**

Let $P = \\{\\, (a, b) : a, b \in \mathbb{Z},\ b \neq 0 \\,\\}$ be the set of integer pairs with nonzero second entry. Define $(a, b) \sim (c, d)$ to mean $ad = bc$.
{% end %}

`Type:` each $(a,b) \in P$ is an ordered pair of integers with $b \neq 0$; the relation $\sim$ is a statement about two pairs, either true or false.
`Why-this-form:` the test is $ad = bc$ rather than $a/b = c/d$ because division is not yet available; cross-multiplication states the equality $\tfrac{a}{b} = \tfrac{c}{d}$ using only integer multiplication, which we already have. The condition $b \neq 0$ is imposed because a denominator of zero would represent division by zero, which has no meaning.

{% callout_tip() %}
**Theorem — The relation is an equivalence relation.**

On $P$, the relation $\sim$ is reflexive, symmetric, and transitive.
{% end %}

**Proof.**

> `Definition:` reflexive, $(a,b) \sim (a,b)$, because $ab = ba$ by commutativity of integer multiplication.
> `Algebra:` symmetric, if $(a,b) \sim (c,d)$ then $ad = bc$, so $cb = da$, which is $(c,d) \sim (a,b)$.
> `Theorem:` for transitivity, suppose $(a,b) \sim (c,d)$ and $(c,d) \sim (e,f)$, so $ad = bc$ and $cf = de$. Multiply the first by $f$ and the second by $b$ to get $adf = bcf = bde$, i.e., $(af)d = (be)d$. Since $d \neq 0$, cancellation in $\mathbb{Z}$ yields $af = be$, so $(a,b) \sim (e,f)$.

## The set of rational numbers

Under $\sim$, the equivalence class of $(1,2)$ is
$$[1,2] = \\{\\, (1,2), (2,4), (3,6), (-1,-2), (-5,-10), \dots \\,\\},$$
and this equivalence class is a single rational number.

{% callout_note() %}
**Definition — Rational numbers.**

A rational number is an equivalence class $[a,b]$ of a pair $(a,b) \in P$ under $\sim$. The set of all such classes is $\mathbb{Q} = P / \sim$. The class $[a,b]$ is written $\dfrac{a}{b}$, and any pair inside it is a representative.
{% end %}

`Type:` $[a,b] \in \mathbb{Q}$ is a set of pairs, and $\mathbb{Q}$ is a set whose members are themselves sets of pairs; the integer $a$ and integer $b$ are only a chosen representative of the class, not the class itself.
`Convention:` the same class has many names, so $\tfrac{1}{2}$ and $\tfrac{2}{4}$ denote the identical rational number; an equation between fractions is an equation between classes, not between the chosen numerators and denominators.

## Well-defined addition and multiplication

Using representatives,
$$\frac{1}{2} + \frac{1}{3} = \frac{1\cdot 3 + 2\cdot 1}{2 \cdot 3} = \frac{5}{6}, \qquad \frac{1}{2}\cdot\frac{1}{3} = \frac{1\cdot 1}{2\cdot 3} = \frac{1}{6}.$$
Replacing $\tfrac12$ by $\tfrac{2}{4}$ gives $\tfrac{2\cdot 3 + 4\cdot 1}{4\cdot 3} = \tfrac{10}{12} = \tfrac{5}{6}$ since $10 \cdot 6 = 12 \cdot 5$. Because each rational has many representatives, independence from the chosen representative must be proved in general.

{% callout_note() %}
**Definition — Operations on classes.**

$\dfrac{a}{b} + \dfrac{c}{d} := \dfrac{ad + bc}{bd}$ and $\dfrac{a}{b}\cdot\dfrac{c}{d} := \dfrac{ac}{bd}$.
{% end %}

`Type:` the outputs are again classes; the denominators $bd$ are nonzero because $b \neq 0$ and $d \neq 0$ in an integral domain, so the results are genuine members of $\mathbb{Q}$.
`Why-this-form:` the sum uses the common denominator $bd$ and combines numerators as $ad + bc$, which is the single fraction equal to $\tfrac{a}{b} + \tfrac{c}{d}$; the product multiplies numerators and denominators separately, matching how a product of two ratios behaves.

{% callout_tip() %}
**Theorem — The operations are well-defined.**

If $\dfrac{a}{b} = \dfrac{a'}{b'}$ and $\dfrac{c}{d} = \dfrac{c'}{d'}$, then the sums and products computed from the two choices of representative are equal as classes.
{% end %}

Proof outline: both parts start from $ab' = a'b$ and $cd' = c'd$. For multiplication, multiply the two equalities together; for addition, scale each equality by the complementary denominators and sum.

**Proof.**

> Hypotheses:
> $$ab' = a'b, \qquad cd' = c'd. \tag{1}$$
>
> Multiplication. The two products are $\dfrac{ac}{bd}$ and $\dfrac{a'c'}{b'd'}$; they are equal as classes exactly when $(ac)(b'd') = (bd)(a'c')$.
> $$(ac)(b'd') = (ab')(cd') = (a'b)(c'd) = (bd)(a'c'). \tag{2}$$
>
> Addition. The two sums are $\dfrac{ad+bc}{bd}$ and $\dfrac{a'd'+b'c'}{b'd'}$; they are equal as classes exactly when $(ad+bc)(b'd') = (bd)(a'd'+b'c')$.
> $$(ad + bc)(b'd') = (ab')(dd') + (cd')(bb') = (a'b)(dd') + (c'd)(bb') = (bd)(a'd' + b'c'). \tag{3}$$
>
> `Assumption:` line $(1)$ restates the two class equalities as cross-multiplications.
> `Algebra:` line $(2)$ regroups the product $(ac)(b'd')$ into $(ab')(cd')$, applies both equalities from $(1)$ to replace $ab'$ by $a'b$ and $cd'$ by $c'd$, then regroups to $(bd)(a'c')$. So the two products are the same class.
> `Algebra:` line $(3)$ expands the left side, applies $(1)$ to each term to replace $ab'$ by $a'b$ and $cd'$ by $c'd$, and collects into $(bd)(a'd'+b'c')$. So the two sums are the same class. $\blacksquare$
>
> `Direct:` the two operations are now functions on $\mathbb{Q}$, not merely on representatives, so any convenient representative may be used in a computation.

## The field of rational numbers

The additive identity is $\tfrac{0}{1}$, the multiplicative identity is $\tfrac{1}{1}$, the additive inverse of $\tfrac{a}{b}$ is $\tfrac{-a}{b}$, and for any nonzero $\tfrac{a}{b}$ ($a \neq 0$) the multiplicative inverse is $\tfrac{b}{a}$ since $\tfrac{a}{b}\cdot\tfrac{b}{a} = \tfrac{ab}{ab} = \tfrac{1}{1}$.

{% callout_tip() %}
**Theorem — Q is a field.**

Under the operations above, $\mathbb{Q}$ is a field: addition is associative and commutative with identity $\tfrac01$ and inverse $\tfrac{-a}{b}$, multiplication is associative and commutative with identity $\tfrac11$, multiplication distributes over addition, and every nonzero $\tfrac{a}{b}$ has the inverse $\tfrac{b}{a}$.
{% end %}

**Proof.**

> `Depends-on:` the ring axioms transfer from $\mathbb{Z}$ through the definitions, by the same one-line pattern used for $\mathbb{Z}/n\mathbb{Z}$: each identity between classes reduces to an identity between the integer numerators and denominators, which holds in $\mathbb{Z}$.

`Type:` a rational $\tfrac{a}{b}$ is nonzero iff $a \neq 0$, so its inverse $\tfrac{b}{a}$ has a nonzero denominator and belongs to $\mathbb{Q}$.

## Order and the embedding of the integers

To compare $\tfrac{1}{2}$ and $\tfrac{2}{3}$, write both with a positive common denominator: $\tfrac{1}{2} = \tfrac{3}{6}$ and $\tfrac{2}{3} = \tfrac46$, and $3 < 4$ gives $\tfrac12 < \tfrac23$.

{% callout_note() %}
**Definition — Order on Q.**

Represent each rational with a positive denominator, which is always possible since $\tfrac{a}{b} = \tfrac{-a}{-b}$. For $\tfrac{a}{b}$ and $\tfrac{c}{d}$ with $b, d > 0$, define $\tfrac{a}{b} < \tfrac{c}{d}$ to mean $ad < bc$.
{% end %}

`Convention:` the denominators are taken positive first, because multiplying an inequality by a negative integer reverses it; fixing positive denominators makes the test $ad < bc$ direct and unambiguous.
`Depends-on:` this order is well-defined and total, and it is compatible with the operations, so $\mathbb{Q}$ is an ordered field; the checks are the same representative-independence pattern as the operations and rest on the order of $\mathbb{Z}$.

{% callout_tip() %}
**Theorem — Z embeds in Q.**

The map $n \mapsto \tfrac{n}{1}$ sends $\mathbb{Z}$ into $\mathbb{Q}$ and preserves addition, multiplication, and order.
{% end %}

**Proof.**

> `Algebra:` $\tfrac{m}{1} + \tfrac{n}{1} = \tfrac{m+n}{1}$ and $\tfrac{m}{1}\cdot\tfrac{n}{1} = \tfrac{mn}{1}$, and $m < n$ gives $\tfrac{m}{1} < \tfrac{n}{1}$; the map is also injective, since $\tfrac{m}{1} = \tfrac{n}{1}$ forces $m = n$. So $\mathbb{Q}$ contains a faithful copy of $\mathbb{Z}$, and the integer $n$ is identified with the rational $\tfrac{n}{1}$.

`Isomorphism:` after this identification the symbol $n$ denotes both an integer and the rational $\tfrac{n}{1}$; the two are different objects (an integer is a credit–debit class, the rational is a numerator–denominator class), but they behave identically under $+$, $\times$, and $<$, so treating them as one is safe.

## Computation

By hand, add two rationals over a common denominator and reduce to lowest terms by dividing numerator and denominator by their gcd (e.g., $\tfrac{4}{6} + \tfrac{9}{6} = \tfrac{13}{6}$ and $\tfrac{2}{6} = \tfrac{1}{3}$).

```python
from math import gcd


def normalize(a: int, b: int) -> tuple[int, int]:
    """Return the lowest-terms representative of a/b with positive denominator.

    Divides out gcd(a, b) and moves any sign to the numerator, so each rational
    has one canonical (numerator, denominator) pair. Requires b != 0.
    """
    if b == 0:
        raise ZeroDivisionError("denominator must be nonzero")
    g = gcd(a, b)
    a, b = a // g, b // g
    if b < 0:                      # keep the denominator positive
        a, b = -a, -b
    return a, b


def add(p: tuple[int, int], q: tuple[int, int]) -> tuple[int, int]:
    """Add two rationals given as (numerator, denominator) pairs."""
    a, b = p
    c, d = q
    return normalize(a * d + b * c, b * d)   # common denominator b*d


def mul(p: tuple[int, int], q: tuple[int, int]) -> tuple[int, int]:
    """Multiply two rationals given as (numerator, denominator) pairs."""
    a, b = p
    c, d = q
    return normalize(a * c, b * d)
# production: use fractions.Fraction, which stores exactly this normalized pair.
```

`Representable:` a rational is stored exactly as a pair of integers, so rational arithmetic is exact; a floating-point number cannot represent $\tfrac13$ exactly, because $\tfrac13$ is not a finite sum of powers of two, so `1/3` in floating point is a nearby value and `0.1 + 0.2 == 0.3` is false. Using integer pairs, or `fractions.Fraction`, avoids this.
`Overflow:` numerators and denominators grow under repeated addition if not reduced, so reducing by the gcd after every operation keeps them small; in a fixed-width integer type, skipping the reduction overflows.

## Examples

**Easy.** Add $\tfrac12 + \tfrac13$. By hand, common denominator $6$: $\tfrac36 + \tfrac26 = \tfrac56$.
```python
add((1, 2), (1, 3))   # -> (5, 6)
```

**Moderate.** Multiply and reduce $\tfrac46 \cdot \tfrac{3}{8}$. By hand, $\tfrac{12}{48} = \tfrac{1}{4}$ after dividing by $\gcd(12,48) = 12$.
```python
mul((4, 6), (3, 8))   # -> (1, 4)
```

**Hard, a compound fraction.** Simplify $\dfrac{\tfrac12 + \tfrac13}{\tfrac14}$. By hand, the numerator is $\tfrac56$, and dividing by $\tfrac14$ multiplies by its inverse $\tfrac41$: $\tfrac56 \cdot \tfrac41 = \tfrac{20}{6} = \tfrac{10}{3}$.
```python
mul(add((1, 2), (1, 3)), (4, 1))   # -> (10, 3)
```

**Edge case, sign normalization.** The pair $(3, -4)$ has a negative denominator; its canonical form moves the sign up, giving $\tfrac{-3}{4}$. By hand, $\tfrac{3}{-4} = \tfrac{-3}{4}$ because $3 \cdot 4 = (-4)(-3)$.
```python
normalize(3, -4)   # -> (-3, 4)
```

**Counterexample A, zero denominator.** The pair $(1, 0)$ is not a rational, because a zero denominator represents division by zero, which is undefined. Failure mode: the defining condition $b \neq 0$ is violated, so no class exists.
```python
normalize(1, 0)   # -> ZeroDivisionError
```

**Counterexample B, floating point is not exact rational arithmetic.** Adding $\tfrac{1}{10} + \tfrac{2}{10}$ as rationals gives exactly $\tfrac{3}{10}$, but the same sum in floating point does not equal the float for $\tfrac{3}{10}$. Failure mode: $\tfrac{1}{10}$ and $\tfrac{3}{10}$ are not representable in binary floating point, a different failure from A, which was an illegal input rather than a representation error.
```python
add((1, 10), (2, 10)), (0.1 + 0.2 == 0.3)   # -> ((3, 10), False)
```

**Disguised use, a slope.** The slope of the line through $(1,2)$ and $(4,8)$ is the rational $\tfrac{8-2}{4-1} = \tfrac63 = \tfrac21 = 2$; slopes, odds ratios, and probabilities are all rational numbers built from integer pairs. By hand the slope reduces to $2$.
```python
normalize(8 - 2, 4 - 1)   # -> (2, 1)
```

**Application, gear ratios.** A gear with $12$ teeth driving a gear with $30$ teeth turns at the rational rate $\tfrac{12}{30} = \tfrac{2}{5}$ of the driver, so the output makes two turns for every five of the input. Domain: mechanical engineering. By hand, $\gcd(12,30) = 6$ reduces $\tfrac{12}{30}$ to $\tfrac{2}{5}$.
```python
normalize(12, 30)   # -> (2, 5)
```

## Summary

`For:` enlarges $\mathbb{Z}$ into the ordered field $\mathbb{Q}$ in which every nonzero element is invertible.

`Assumes:` the integral-domain cancellation property of $\mathbb{Z}$ (used for transitivity of $\sim$) and equivalence-class quotients.

`Produces:` $\mathbb{Q} = P/\sim$, well-defined field operations, a compatible total order, and the order-preserving embedding $n \mapsto \tfrac{n}{1}$ identifying $\mathbb{Z} \subset \mathbb{Q}$.

`Pattern-match:` this quotient construction generalizes to the field of fractions of any integral domain. What $\mathbb{Q}$ still lacks is order completeness, addressed in [The Real Number System](@/math/analysis/real-number-system.md).
