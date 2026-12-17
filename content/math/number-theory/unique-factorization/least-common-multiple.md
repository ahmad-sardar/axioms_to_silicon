+++
title = "Least Common Multiple"
date = 2026-07-14
weight = 9
aliases = ["/axiomstosilicon/mathematics/number-theory/unique-factorization/Least Common Multiple/"]


[extra]
pillar = "math"
track = "Unique Factorization"
status = "Verified"
summary = "Universal property of $\\mathrm{lcm}(a, b)$, exact duality identity $\\gcd(a, b) \\cdot \\mathrm{lcm}(a, b) = ab$ for positive integers, and $p$-adic valuation characterization $v_p(\\mathrm{lcm}) = \\max(v_p(a), v_p(b))$."
related = [
  "math/number-theory/unique-factorization/gcd-properties-and-coprimality.md",
  "math/number-theory/unique-factorization/canonical-form-and-divisor-structure.md"
]
+++

## Least common multiple and its duality with the gcd

Whereas $\gcd(a,b)$ is the largest integer dividing both $a$ and $b$, the least common multiple $\mathrm{lcm}(a,b)$ is the smallest positive integer divisible by both. It appears when adding fractions and aligning periodic cycles, and satisfies $\gcd(a,b)\cdot\mathrm{lcm}(a,b) = ab$.

## Dependency map

```mermaid
graph TD
    DA["The Division Algorithm"] --> UNIV["lcm universal property:<br/>lcm divides every common multiple"]
    RED["gcd reduction: a', b' coprime"] --> ID["gcd(a,b) * lcm(a,b) = ab"]
    CDR["coprime-divisibility rule"] --> ID
    UNIV --> ID
    CF["canonical form: v_p"] --> EXP["v_p(lcm) = max(v_p(a), v_p(b))"]
    EXP --> ID
    ID --> FORM["lcm(a,b) = ab / gcd(a,b)"]
```

## The lcm and its universal characterization

For example, the positive multiples of $4$ are $4, 8, 12, 16, \dots$ and those of $6$ are $6, 12, 18, 24, \dots$. Their common multiples are $12, 24, 36, \dots$, so $\mathrm{lcm}(4,6) = 12$, and every common multiple is a multiple of $12$.

{% callout_note() %}
**Definition — Least common multiple.**

For positive integers $a, b$, $\mathrm{lcm}(a,b)$ is the smallest positive common multiple, meaning the smallest positive integer divisible by both.
{% end %}

{% callout_tip() %}
**Theorem — Universal characterization of the lcm.**

$m = \mathrm{lcm}(a,b)$ if and only if
$$\text{(i) } a \mid m \text{ and } b \mid m, \qquad \text{(ii) every common multiple } M \text{ satisfies } m \mid M. \tag{1}$$
{% end %}

**Proof.**

> $$M = m q + r, \qquad 0 \le r < m \tag{2}$$
> $$r = M - mq \tag{3}$$
>
> `Depends-on:` line $(2)$ is [The Division Algorithm](@/math/number-theory/unique-factorization/division-algorithm.md). Line $(3)$ solves for $r$.
> `Property:` $a \mid M$ and $a \mid m$ give $a \mid r$ by linearity; likewise $b \mid r$. So $r$ is a common multiple with $0 \le r < m$; if $r > 0$ it is a positive common multiple below the least one $m$, impossible. So $r = 0$ and $m \mid M$. $\blacksquare$

`Why-this-form:` this is the exact dual of the gcd argument, with the division algorithm's strict bound $r < m$ forcing $r = 0$. "Smallest" is upgraded to "divides every common multiple."

## The product identity

For $a = 12$ and $b = 18$, $\gcd(12,18) = 6$ and $\mathrm{lcm}(12,18) = 36$, and $6 \cdot 36 = 216 = 12 \cdot 18$.

{% callout_tip() %}
**Theorem — The gcd–lcm product.**

For positive integers $a, b$:
$$\gcd(a,b)\cdot\mathrm{lcm}(a,b) = ab. \tag{4}$$
{% end %}

We give two proofs: one using coprime reduction, and a second via prime exponents.

**Proof.**

> Write $g = \gcd(a,b)$, $a = g a'$, $b = g b'$, with $\gcd(a',b') = 1$ (reduction, from [GCD Properties and Coprimality](@/math/number-theory/unique-factorization/gcd-properties-and-coprimality.md)). Claim $\mathrm{lcm}(a,b) = g a' b'$.
>
> $$a = ga' \mid ga'b', \qquad b = gb' \mid ga'b' \tag{5}$$
> $$M = ak = ga'k, \qquad b \mid M \implies b' \mid a'k \implies b' \mid k \tag{6}$$
> $$M = ga'k = ga'(b'j) = (ga'b')\\,j \tag{7}$$
> $$g\cdot(ga'b') = g^2 a'b', \qquad ab = (ga')(gb') = g^2 a'b' \tag{8}$$
>
> `Algebra:` line $(5)$ shows $ga'b'$ is a common multiple: $ga'b' = ab' = ba'$.
>
> `Depends-on:` line $(6)$: from $b \mid M$, cancel $g$ to get $b' \mid a'k$; since $\gcd(a',b')=1$, the coprime-divisibility rule gives $b' \mid k$, so $k = b'j$.
>
> `Algebra:` line $(7)$ shows $ga'b' \mid M$; with $(5)$ and the universal property $(1)$, $\mathrm{lcm}(a,b) = ga'b'$.
>
> `Algebra:` line $(8)$ evaluates both sides of $(4)$ to $g^2 a'b'$, so they are equal. $\blacksquare$

## The product identity — proof via exponents

{% callout_tip() %}
**Theorem — Exponent formula for the lcm.**

$v_p(\mathrm{lcm}(a,b)) = \max(v_p(a), v_p(b))$ for every prime $p$.
{% end %}

**Proof.**

> `Depends-on:` a common multiple $M$ has $v_p(M) \ge v_p(a)$ and $v_p(M) \ge v_p(b)$, so $v_p(M) \ge \max$; the smallest such $M$ takes each exponent equal to $\max$.
>
> $$\min(i,j) + \max(i,j) = i + j \tag{9}$$
> $$v_p(\gcd\cdot\mathrm{lcm}) = \min(i,j) + \max(i,j) = i + j = v_p(ab) \tag{10}$$
>
> `Algebra:` line $(9)$ holds because $\min$ and $\max$ are just the two numbers $i = v_p(a)$, $j = v_p(b)$ in the two positions, so their sum is $i + j$ either way.
>
> `Depends-on:` line $(10)$ uses that exponents add under multiplication, the gcd formula $v_p(\gcd) = \min$ from [GCD Properties and Coprimality](@/math/number-theory/unique-factorization/gcd-properties-and-coprimality.md), and the lcm formula. Since $v_p(\gcd\cdot\mathrm{lcm}) = v_p(ab)$ for all primes $p$, canonical-form uniqueness gives $\gcd\cdot\mathrm{lcm} = ab$. $\blacksquare$

For $12 = 2^2\\,3$ and $18 = 2\\,3^2$: at $p=2$, $\min(2,1)+\max(2,1) = 1+2 = 3$; at $p=3$, $\min(1,2)+\max(1,2) = 1+2 = 3$; hence $\gcd\cdot\mathrm{lcm} = 2^3 3^3 = 216 = 12\cdot 18$.

## Consequences

{% callout_note() %}
**Equation — Working formula.**

$$\mathrm{lcm}(a,b) = \frac{ab}{\gcd(a,b)}. \tag{11}$$
{% end %}

`Depends-on:` rearranged from $(4)$; the lcm is computed by running the Euclidean algorithm for the gcd, then one division. Example: $\mathrm{lcm}(12,18) = 12\cdot 18/6 = 36$.

{% callout_tip() %}
**Property — Specializations.**

If $\gcd(a,b) = 1$ then $\mathrm{lcm}(a,b) = ab$. Scaling: $\mathrm{lcm}(ka,kb) = |k|\\,\mathrm{lcm}(a,b)$.
{% end %}

`Type:` coprime numbers share no factors to save, so their lcm is the full product; scaling shifts each exponent's $\max$ by $v_p(k)$.

{% callout_warning() %}
**Distinction — Two numbers only.**

The identity $(4)$ is a two-number fact. For three or more, $\gcd(a,b,c)\cdot\mathrm{lcm}(a,b,c)$ is generally not $abc$, because at a single prime the middle exponent is dropped by both $\min$ and $\max$, so the three exponents do not sum correctly.
{% end %}

## Summary

`For:` the lcm is the smallest common multiple, dual to the gcd, and $(4)$ links the two so one is computed from the other.

`Assumes:` [The Division Algorithm](@/math/number-theory/unique-factorization/division-algorithm.md) for the universal property; the reduction and coprime-divisibility rule from [GCD Properties and Coprimality](@/math/number-theory/unique-factorization/gcd-properties-and-coprimality.md) for the first proof; the canonical form for the second.

`Produces:` the lcm universal characterization $(1)$; the identity $\gcd\cdot\mathrm{lcm} = ab$; the exponent formula $v_p(\mathrm{lcm}) = \max$; and the working formula $(11)$.

`Pattern-match:` reach for the lcm whenever two cycles must realign (adding fractions, coincident periods), for the identity whenever a gcd is known and the lcm is wanted or the reverse, and for the $\min$/$\max$ exponent view whenever a gcd–lcm fact must be proved cleanly.
