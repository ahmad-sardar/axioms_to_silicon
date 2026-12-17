+++
title = "Fundamental Theorem of Arithmetic"
date = 2026-07-08
weight = 3
aliases = ["/axiomstosilicon/mathematics/number-theory/unique-factorization/Fundamental Theorem of Arithmetic/"]


[extra]
pillar = "math"
track = "Unique Factorization"
status = "Verified"
summary = "Direct existence and minimal-counterexample uniqueness proofs that every integer $n > 1$ factors uniquely into primes up to order, separating prime decomposition from Euclid's lemma."
related = [
  "math/number-theory/unique-factorization/canonical-form-and-divisor-structure.md",
  "math/number-theory/unique-factorization/failure-of-unique-factorization-z-sqrt-minus-5.md"
]
+++

## Existence and uniqueness of prime factorization

The theorem consists of two separate statements: every integer $n > 1$ factors into primes (existence), and that factorization is unique up to the order of the factors (uniqueness).

Consider factoring $360$ from two different starting splits:

$$360 = 4 \cdot 90 = (2 \cdot 2)(9 \cdot 10) = (2 \cdot 2)(3 \cdot 3)(2 \cdot 5) = 2^3\\, 3^2\\, 5 \tag{1}$$

$$360 = 8 \cdot 45 = (2 \cdot 2 \cdot 2)(5 \cdot 9) = (2^3)(5)(3^2) = 2^3\\, 3^2\\, 5 \tag{2}$$

Both routes start differently ($4 \cdot 90$ vs. $8 \cdot 45$) but end with the same prime factors and multiplicities: three $2$s, two $3$s, and one $5$.

Existence and uniqueness are independent claims: in $\mathbb{Z}[\sqrt{-5}]$, factorizations into irreducibles exist but are not unique. Each half must therefore be proved separately.

## Dependency map

```mermaid
graph TD
    WO["Well-ordering principle:<br/>a nonempty set of positive<br/>integers has a least element"]
    DEF["Recalled: prime, composite,<br/>the unit 1"]
    DIV["Recalled: divisibility linearity<br/>d divides a and b implies<br/>d divides a - b"]

    WO --> EX["Existence:<br/>every n > 1 is a product of primes"]
    DEF --> EX
    WO --> UN["Uniqueness:<br/>that product is forced up to order"]
    DIV --> UN
    DEF --> UN
    EX --> CF["Canonical Form and Divisor Structure"]
    UN --> CF
    DEFER["Held back: Euclid's lemma, gcd, Bezout<br/>(waiting for the Euclidean Algorithm)"]
    DEFER -. "not used here" .-> UN
```

Both proofs use the well-ordering principle via minimal counterexamples, and uniqueness additionally uses divisibility linearity. The dashed node marks the tools avoided here; see [Euclid's Lemma and Unique Factorization Revisited](@/math/number-theory/unique-factorization/euclids-lemma-and-unique-factorization.md) for the standard proof using Euclid's lemma.

## Definitions and prerequisites

{% callout_note() %}
**Definition — Prime, composite, unit.**

An integer $p > 1$ is **prime** when its only positive divisors are $1$ and $p$. An integer $n > 1$ is **composite** when it is not prime, so $n = ab$ with $1 < a < n$ and $1 < b < n$. The number $1$ is a **unit**: it divides $1$, so it is neither prime nor composite.
{% end %}

`Type:` each of $p, n, a, b \in \mathbb{Z}$.
`Convention:` composite is the exact negation of prime among integers above $1$, so every $n > 1$ is prime or composite with no third case.

{% callout_tip() %}
**Property — Divisibility and its linearity.**

$a \mid b$ means there is $k \in \mathbb{Z}$ with $b = ak$. If $d \mid x$ and $d \mid y$ then $d \mid (mx + ny)$ for all $m, n \in \mathbb{Z}$.
{% end %}

**Proof.**

> `Depends-on:` [Divisibility](@/math/number-theory/unique-factorization/divisibility.md) develops the relation $a \mid b$ and its linearity; the linearity used here is immediate from $x = ds$, $y = dt$, so $mx + ny = d(ms + nt)$.

## The statement

{% callout_tip() %}
**Theorem — Existence of a prime factorization.**

Every integer $n > 1$ can be written as a product of primes.
{% end %}
`Convention:` if $n$ is itself prime, such as $n = 7$, the product has a single factor. A product of primes is allowed to have length one.


{% callout_tip() %}
**Theorem — Uniqueness up to order.**

If $n = p_1 p_2 \cdots p_r$ and $n = q_1 q_2 \cdots q_s$ with all $p_i, q_j$ prime, then $r = s$, and after reordering, $p_i = q_i$ for every $i$.
{% end %}

> `Why-this-form:` "up to order" means two factorizations count as equal if one is a rearrangement of the other, since multiplication is commutative and associative. Equivalently, the multiset of prime factors (which tracks multiplicities without order, e.g., $\\{2,2,3\\} = \\{3,2,2\\}$) is uniquely determined.

## Existence

Factoring $90$ illustrates the descent: $90 = 9 \cdot 10$, then $9 = 3 \cdot 3$ and $10 = 2 \cdot 5$, yielding $90 = 2 \cdot 3^2 \cdot 5$. Each step replaces a composite integer by two strictly smaller factors greater than $1$, which cannot continue indefinitely. The proof formalizes this with the well-ordering principle.

Proof outline: collect all integers $n > 1$ with no prime factorization into a set $C$. If $C$ is nonempty, let $n$ be its least element. Then $n$ cannot be prime (a prime is a length-one product of primes) and cannot be composite (its two factors lie in $(1, n)$, so both factor into primes and so does their product). Hence $C = \varnothing$.

**Proof.**

> $$C = \\{\\, n \in \mathbb{Z} : n > 1 \text{ and } n \text{ is not a product of primes} \\,\\} \tag{3}$$
>
> $$\text{Assume } C \neq \varnothing, \qquad n = \text{least element of } C \tag{4}$$
>
> $$\text{for every } m \text{ with } 1 < m < n, \quad m \text{ is a product of primes} \tag{5}$$
>
> Case A, $n$ prime:
> $$n = n \text{ is a product of primes of length one} \tag{6}$$
>
> Case B, $n$ composite:
> $$n = ab, \quad 1 < a < n, \quad 1 < b < n \tag{7}$$
> $$a = p_1 \cdots p_j, \quad b = p_{j+1} \cdots p_k, \quad \text{all prime} \tag{8}$$
> $$n = ab = p_1 \cdots p_j\\, p_{j+1} \cdots p_k \tag{9}$$
>
> `Definition:` line $(3)$ collects all counterexamples; each is a positive integer above $1$.
>
> `Depends-on:` line $(4)$ applies the well-ordering principle: a nonempty set of positive integers has a least element.
>
> `Theorem:` line $(5)$ reads "least": no integer strictly between $1$ and $n$ lies in $C$, so by $(3)$ each is a product of primes.
>
> `Convention:` line $(6)$ uses the length-one convention, so a prime $n$ is a product of primes, contradicting $n \in C$.
>
> `Definition:` line $(7)$ uses that a non-prime $n > 1$ is composite, giving two factors strictly between $1$ and $n$.
>
> `Theorem:` line $(8)$ applies $(5)$ to $a$ and $b$, since both lie in $(1, n)$.
>
> `Algebra:` line $(9)$ concatenates the two prime lists; a product of primes results, contradicting $n \in C$.
>
> Both cases contradict $n \in C$, and the two cases are exhaustive. So $C = \varnothing$, and every integer $n > 1$ is a product of primes. $\blacksquare$
>
> `POV:` the same argument reads as strong induction, since well-ordering and strong induction on the positive integers are equivalent. The inductive hypothesis "every $m$ with $1 < m < n$ already factors" plays the exact role of line $(5)$.

## Uniqueness

Because $\mathbb{Z}$ has unique factorization, there is no concrete counterexample to trace. The two algebraic steps used below are the distributive identity $(q_1 - p_1)q_2 = q_1 q_2 - p_1 q_2$ (e.g., $(7-5)\cdot 3 = 7\cdot 3 - 5\cdot 3 = 6$) and divisibility linearity (e.g., $3 \mid 12$ and $3 \mid 6$ gives $3 \mid (12 - 6)$).

Proof outline: suppose some integer has two distinct prime multisets, and let $n$ be the least such integer. Let $p_1$ be the smallest prime appearing in either factorization; by minimality $p_1$ cannot appear in the other list, so $p_1 < q_1$. Construct $N = (q_1 - p_1)\\, q_2 \cdots q_s$. Since $1 < N < n$, $N$ factors uniquely. Writing $N = n - p_1 q_2 \cdots q_s$ shows $p_1 \mid N$, so $p_1$ must divide $q_1 - p_1$; linearity then yields $p_1 \mid q_1$, contradicting $p_1 < q_1$.

**Proof.**

> $$C = \\{\\, n \in \mathbb{Z} : n > 1 \text{ and } n \text{ has two prime factorizations differing as multisets} \\,\\} \tag{10}$$
> $$\text{Assume } C \neq \varnothing, \qquad n = \text{least element of } C \tag{11}$$
> $$\text{every } m \text{ with } 1 < m < n \text{ factors uniquely} \tag{12}$$
> $$n = p_1 \cdots p_r = q_1 \cdots q_s, \qquad p_1 \le \cdots \le p_r, \ \ q_1 \le \cdots \le q_s \tag{13}$$
> $$p_1 \text{ is the smallest prime in either list, placed in the } p\text{-list; then } p_1 < q_1 \le q_j \tag{14}$$
> $$N = (q_1 - p_1)\\, q_2 q_3 \cdots q_s \tag{15}$$
> $$N = q_1 q_2 \cdots q_s - p_1 q_2 \cdots q_s = n - p_1 q_2 \cdots q_s \tag{16}$$
> $$N = p_1 p_2 \cdots p_r - p_1 q_2 \cdots q_s = p_1\\,(p_2 \cdots p_r - q_2 \cdots q_s) \tag{17}$$
> $$1 < N < n \tag{18}$$
> $$p_1 \mid N \tag{19}$$
> $$p_1 \mid (q_1 - p_1) \tag{20}$$
> $$p_1 \mid \big[(q_1 - p_1) + p_1\big] = q_1 \tag{21}$$
> $$p_1 = q_1 \tag{22}$$
>
> `Definition:` line $(10)$ collects integers with two factorizations differing in some prime's multiplicity, not merely in order.
>
> `Depends-on:` line $(11)$ applies well-ordering to select the least counterexample.
>
> `Theorem:` line $(12)$ is minimality: nothing below $n$ is a counterexample, and by existence each such $m$ has exactly one factorization.
>
> `Assumption:` line $(13)$ records the two factorizations from $n \in C$, sorted so size-indexing is available.
>
> `Theorem:` line $(14)$ has a cancellation sub-argument. If $p_1$ occurred in the $q$-list, divide both factorizations by $p_1$ to get two factorizations of $n/p_1$, which lies in $(1, n)$, so by $(12)$ they match; restoring $p_1$ makes the original lists match, contradicting $n \in C$. So $p_1$ is absent from the $q$-list, and being smallest overall gives $p_1 < q_1$.
>
> `Definition:` line $(15)$ builds the auxiliary integer; $q_1 - p_1 \ge 1$ by $(14)$ and $q_2 \cdots q_s$ is nonempty since $s \ge 2$.
>
> `Algebra:` line $(16)$ is the distributive law, and the first term is $n$ by $(13)$.
> `Algebra:` line $(17)$ substitutes the other expression $n = p_1 \cdots p_r$ and factors out $p_1$.
>
> `Theorem:` line $(18)$ bounds $N$: $N \ge q_2 \ge 2$ gives $N > 1$, and $q_1 - p_1 < q_1$ gives $N < n$, so by $(12)$ the integer $N$ factors uniquely.
>
> `Depends-on:` line $(19)$ reads $(17)$: $N = p_1 \cdot (\text{integer})$, so $p_1 \mid N$, and $p_1$ appears in the unique factorization of $N$.
>
> `Theorem:` line $(20)$ uses $(15)$ with uniqueness of $N$: the factorization of $N$ is built from the primes of $q_1 - p_1$ together with $q_2, \dots, q_s$; by $(14)$, $p_1$ is not any $q_j$, so $p_1$ must divide $q_1 - p_1$.
>
> `Property:` line $(21)$ applies linearity to $p_1 \mid (q_1 - p_1)$ and $p_1 \mid p_1$, and the sum is $q_1$.
>
> `Definition:` line $(22)$ uses that a prime $q_1$ has only divisors $1$ and $q_1$, and $p_1 > 1$, so $p_1 = q_1$.
>
> Line $(22)$ contradicts $p_1 < q_1$ from $(14)$. So $C = \varnothing$: no integer above $1$ has two factorizations differing as multisets. With existence, every integer above $1$ has exactly one prime factorization up to order. $\blacksquare$

## Summary

`For:` the theorem makes "the prime factorization of $n$" a single well-defined object, which is what lets [Canonical Form and Divisor Structure](@/math/number-theory/unique-factorization/canonical-form-and-divisor-structure.md) define the exponent of a prime in $n$ as a definite number.

`Assumes:` the well-ordering principle at lines $(4)$ and $(11)$ (via minimality at $(5)$ and $(12)$), plus divisibility linearity at line $(21)$.

`Produces:` existence and uniqueness (up to order) of prime factorizations for all $n > 1$, proved via the auxiliary integer $N$ at $(15)$ and its two expressions at $(19)$ and $(20)$.

`Pattern-match:` justifies treating the prime exponents of $n$ as well-defined (used in irrationality of $\sqrt{2}$, divisor counting, and contrasting non-UFD rings such as $\mathbb{Z}[\sqrt{-5}]$). The minimal-counterexample descent parallels [The Euclidean Algorithm and the GCD](@/math/number-theory/unique-factorization/euclidean-algorithm-and-gcd.md).
