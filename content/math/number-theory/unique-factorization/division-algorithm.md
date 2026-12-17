+++
title = "The Division Algorithm"
date = 2026-07-07
weight = 2
aliases = ["/axiomstosilicon/mathematics/number-theory/unique-factorization/The Division Algorithm/"]


[extra]
pillar = "math"
track = "Unique Factorization"
status = "Verified"
summary = "Existence and uniqueness of quotient $q$ and remainder $r$ in $a = bq + r$ with $0 \\le r < b$ via the Well-Ordering Principle—the strict remainder bound driving termination of the Euclidean algorithm."
related = [
  "math/number-theory/unique-factorization/divisibility.md",
  "math/number-theory/unique-factorization/euclidean-algorithm-and-gcd.md"
]
+++

## Remainder strictly smaller than the divisor

[The Euclidean Algorithm and the GCD](@/math/number-theory/unique-factorization/euclidean-algorithm-and-gcd.md) relies on dividing an integer $a$ by a positive integer $b$ to obtain a remainder strictly smaller than $b$. That strict bound guarantees the remainders decrease at each step and the algorithm terminates.

## Dependency map

```mermaid
graph TD
    WO["Well-ordering principle:<br/>a nonempty set of nonnegative<br/>integers has a least element"]
    WO --> EX["Existence:<br/>a = bq + r with 0 <= r < b"]
    UNIQ["Bound r, r' in [0, b):<br/>a multiple of b smaller<br/>than b must be 0"] --> UN["Uniqueness of q and r"]
    EX --> DA["Division algorithm:<br/>unique quotient and remainder"]
    UN --> DA
    DA --> EUC["The Euclidean Algorithm and the GCD"]
```

Existence uses well-ordering; uniqueness uses only a bound on multiples of $b$.

## The statement

For example, dividing $17$ by $5$ gives $17 = 5 \cdot 3 + 2$ with $2 < 5$, and dividing $17$ by $6$ gives $17 = 6 \cdot 2 + 5$ with $5 < 6$. After subtracting as many whole multiples of the divisor as fit, the remainder is always strictly smaller than the divisor.

{% callout_tip() %}
**Theorem — Division algorithm.**

For any integer $a$ and any positive integer $b$, there exist unique integers $q$ and $r$ with
$$a = bq + r, \qquad 0 \le r < b. \tag{1}$$
$q$ is the quotient and $r$ is the remainder.
{% end %}

`Type:` $a \in \mathbb{Z}$, $b \in \mathbb{Z}_{>0}$, and $q, r \in \mathbb{Z}$.

{% callout_note() %}
**Axiom — Well-ordering principle.**

Every nonempty set of nonnegative integers has a least element, meaning a member no larger than any other.
{% end %}

`Why-this-form:` this is taken as a basic property of the integers here and drives the existence proof below.

## Existence

Form the set of nonnegative remainders $a - bq$. It is nonempty, so by well-ordering it has a least element $r$. Then $a = bq + r$ with $r \ge 0$, and $r < b$ because otherwise $r - b$ would be a smaller nonnegative element of the set.

**Proof.**

> $$S = \\{\\, a - bq : q \in \mathbb{Z}, \ a - bq \ge 0 \\,\\} \tag{2}$$
> $$r = \text{least element of } S, \quad r = a - bq \text{ for the matching } q \tag{3}$$
> $$\text{if } r \ge b, \text{ then } r - b = a - b(q+1) \ge 0, \text{ so } r - b \in S \tag{4}$$
>
> `Definition:` line $(2)$ collects the nonnegative candidate remainders; $S$ is nonempty because a very negative $q$ makes $a - bq$ large and positive.
> `Depends-on:` line $(3)$ applies well-ordering to $S$; $a = bq + r$ and $r \ge 0$ follow by membership.
> `Algebra:` line $(4)$ shows $r \ge b$ is impossible: $r - b$ would be a smaller element of $S$, contradicting minimality of $r$. Hence $r < b$. $\blacksquare$

## Uniqueness

Given two representations of $a$, their remainders differ by a multiple of $b$ whose magnitude is strictly less than $b$, so that difference must be $0$.

**Proof.**

> $$a = bq + r = bq' + r', \qquad 0 \le r, r' < b \tag{5}$$
> $$b(q - q') = r' - r, \qquad -b < r' - r < b \tag{6}$$
> $$r' - r = 0, \qquad q = q' \tag{7}$$
>
> `Assumption:` line $(5)$ posits two valid representations.
> `Algebra:` line $(6)$ subtracts them, so $b \mid (r' - r)$, and $r, r' \in [0, b)$ bounds the difference strictly between $-b$ and $b$.
> `Theorem:` line $(7)$ uses that the only multiple of $b$ strictly between $-b$ and $b$ is $0$, giving $r = r'$; then $b(q - q') = 0$ with $b > 0$ gives $q = q'$. $\blacksquare$

## Summary

`For:` produces a unique quotient and remainder $0 \le r < b$ for any integer $a$ and positive $b$.

`Assumes:` the well-ordering principle at line $(3)$; uniqueness uses only that the sole multiple of $b$ strictly between $-b$ and $b$ is $0$.

`Produces:` existence and uniqueness of $q, r$ in $a = bq + r$ with $0 \le r < b$.

`Pattern-match:` underlies modular arithmetic ($r = a \bmod b$) and every step of [The Euclidean Algorithm and the GCD](@/math/number-theory/unique-factorization/euclidean-algorithm-and-gcd.md).
